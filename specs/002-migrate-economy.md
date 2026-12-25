# Spec 002: Migrate `economy` Cog from JSON to PostgreSQL + Redis

- **Status:** Approved
- **Workflow:** `/db-migration src/bot/cogs/economy.py`
- **Target Cog:** `src/bot/cogs/economy.py`
- **Layers Touched:**
  - `alembic/env.py`, `alembic/versions/<rev>_add_economy_tables.py`
  - `src/repositories/database.py`, `src/repositories/redis_client.py`
  - `src/repositories/models/base.py`, `src/repositories/models/economy.py`
  - `src/repositories/economy_repository.py`, `src/repositories/economy_cache.py`
  - `src/services/economy_dtos.py`, `src/services/economy_service.py`
  - `src/bot/container.py` (DI container for async DB/Redis/services), `src/bot/cogs/economy.py`
  - `tests/test_economy.py`
  - `pyproject.toml` (remove `src/bot/cogs/economy.py` from ruff ignore list once refactored)

---

## 1. Current JSON Usage & Risk Analysis

### 1.1 Legacy JSON Structure (`data/all_data.json`)
`src/bot/cogs/economy.py` performs synchronous `open(filename, 'r')` / `json.dump()` on every event and command, reading and mutating:

| Legacy JSON Path | Purpose | Used By |
| --- | --- | --- |
| `[0][guild_id][0]['economy']` | `'on'` / `'off'` feature toggle | All commands & `on_message` |
| `[0][guild_id][2]['bot-commander-role']` | Guild role ID (`0` if unset) granting admin economy access | `addmoney`, `shop_add`, `shop_remove`, `shop_edit` |
| `[0][guild_id][1]['economy']['value']` | Currency symbol (default `'💎'`) | All commands |
| `[0][guild_id][1]['economy']['start-balance']` | Default starting balance for new accounts (default `0`) | Set by `customization.py`; used for new user initialization |
| `[0][guild_id][1]['economy']['disabled-money-channels']` | List of channel IDs excluded from message rewards | `on_message` |
| `[0][guild_id][1]['economy']['limit']` | Ephemeral list of user IDs on 60s message cooldown (`asyncio.sleep(60)` + file rewrite) | `on_message` |
| `[0][guild_id][1]['economy']['main']['balance'][user_id]` | User balance (`int` up to `10**18` or `'inf'`) | All commands & `on_message` |
| `[0][guild_id][1]['economy']['main']['marry'][user_id]` | Partner `user_id` (stored twice, one entry per partner) | `marry`, `divorce`, `profile` |
| `[0][guild_id][1]['economy']['shop'][role_name]` | Role shop price keyed by mutable `role.name` | `shop_add`, `shop_remove`, `shop_edit`, `shop`, `buy`, `sell_role`, `open_case` |

### 1.2 Concurrency Risks, Hot Paths & Legacy Bugs Identified
1. **Lost Updates & Double-Spend (CRITICAL):** Every command does read-modify-write on a single JSON file without locking. Concurrent `pay`, `casino`, `buy`, `marry`, or `open_case` calls can overwrite each other or spend the same balance multiple times.
2. **`on_message` Hot Path & Stuck Cooldowns (CRITICAL):** Fires on every guild message, reading and writing the entire JSON file twice per reward and sleeping 60 seconds in-memory before rewriting again. A restart leaves users permanently stuck in `limit`.
3. **Blocking I/O on Event Loop:** Synchronous `open()` + `json.load()` + `json.dump()` blocks the asyncio event loop.
4. **In-Memory Command Cooldowns:** `@commands.cooldown` on `work` (6h) and `daily_bonus` (24h) resets on bot restart.
5. **Legacy Functional Bugs Fixed During Migration:**
   - `balance` (no member arg): referenced nonexistent `user_data` key and passed `str(id)` into `Counter.most_common().index(...)` (tuple list, 0-indexed, breaks with `'inf'`).
   - `addmoney`, `casino`, `work`, `daily_bonus`, `profile`: read `[1]['value']` instead of `[1]['economy']['value']`.
   - `casino`: compared raw localized slot (`'красный'`) to `random.choice(['red', 'black'])` so Russian aliases could never win.
   - `divorce`: read `[1]['marry']` instead of `[1]['economy']['main']['marry']` and only removed the caller, leaving the spouse still married.
   - `buy`: had `role=discord.Role` (default value) instead of `role: discord.Role` (type annotation).
   - `open_case`: called `.remove()` on `dict_values` (`AttributeError`).
   - `shop`: keyed items by mutable `role.name` instead of immutable Discord `role_id`; did not validate `price > 0`.
   - `profile`: raised `KeyError` when a user was unmarried.
   - `discord.py` 2.x compatibility: replace deprecated `.avatar_url` / `.icon_url` with `.display_avatar.url` / `ctx.guild.icon.url if ctx.guild.icon else None`, and guard `self.client.get_user(...)` against `None`.

---

## 2. PostgreSQL Schema Design

All identifiers are lowercase `snake_case`, Discord snowflakes use `BIGINT`, balances/prices use `BIGINT` (`0` to `10**18`), booleans use `BOOLEAN`, strings use `TEXT`, timestamps use `TIMESTAMPTZ`.

### 2.1 Tables & Constraints

#### `economy_guild_configs`
Per-guild economy settings (parent table for cascade deletes when a guild is removed).

| Column | Type | Constraints / Default |
| --- | --- | --- |
| `guild_id` | `BIGINT` | `PRIMARY KEY` |
| `enabled` | `BOOLEAN` | `NOT NULL DEFAULT FALSE` |
| `currency_symbol` | `TEXT` | `NOT NULL DEFAULT '💎'`, `CHECK (char_length(currency_symbol) BETWEEN 1 AND 64)` |
| `start_balance` | `BIGINT` | `NOT NULL DEFAULT 0`, `CHECK (start_balance >= 0 AND start_balance <= 1000000000000000000)` |
| `bot_commander_role_id` | `BIGINT` | `NULL` (`NULL` = unset; replaces legacy `0`) |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| `updated_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |

#### `economy_disabled_channels`
Channels where `on_message` passive currency accrual is disabled.

| Column | Type | Constraints / Default |
| --- | --- | --- |
| `guild_id` | `BIGINT` | `NOT NULL REFERENCES economy_guild_configs(guild_id) ON DELETE CASCADE` |
| `channel_id` | `BIGINT` | `NOT NULL` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| **PK** | | `PRIMARY KEY (guild_id, channel_id)` (also covers `guild_id` FK) |

#### `economy_marriages`
Single authoritative row per married couple inside a guild (canonical ordering `user_a_id < user_b_id`). Deleting this row atomically divorces both users.

| Column | Type | Constraints / Default |
| --- | --- | --- |
| `id` | `BIGINT` | `GENERATED ALWAYS AS IDENTITY PRIMARY KEY` |
| `guild_id` | `BIGINT` | `NOT NULL REFERENCES economy_guild_configs(guild_id) ON DELETE CASCADE` |
| `user_a_id` | `BIGINT` | `NOT NULL` |
| `user_b_id` | `BIGINT` | `NOT NULL` |
| `married_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| **Checks & Uniques** | | `CHECK (user_a_id < user_b_id)`, `UNIQUE (guild_id, user_a_id, user_b_id)` |

#### `economy_accounts`
Per-user balance and active marriage pointer within a guild.

| Column | Type | Constraints / Default |
| --- | --- | --- |
| `guild_id` | `BIGINT` | `NOT NULL REFERENCES economy_guild_configs(guild_id) ON DELETE CASCADE` |
| `user_id` | `BIGINT` | `NOT NULL` |
| `balance` | `BIGINT` | `NOT NULL DEFAULT 0`, `CHECK (balance >= 0 AND balance <= 1000000000000000000)` |
| `is_infinite` | `BOOLEAN` | `NOT NULL DEFAULT FALSE` |
| `marriage_id` | `BIGINT` | `NULL REFERENCES economy_marriages(id) ON DELETE SET NULL` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| `updated_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| **PK** | | `PRIMARY KEY (guild_id, user_id)` (covers `guild_id` FK) |

> **Monogamy guarantee:** Because each `(guild_id, user_id)` has a single row in `economy_accounts`, locking both partner rows in `ORDER BY user_id ASC FOR UPDATE` and verifying `marriage_id IS NULL` before inserting into `economy_marriages` and setting `marriage_id` on both accounts guarantees a user can never be in two marriages concurrently.

#### `economy_shop_items`
Purchasable roles per guild, keyed by immutable Discord `role_id`.

| Column | Type | Constraints / Default |
| --- | --- | --- |
| `guild_id` | `BIGINT` | `NOT NULL REFERENCES economy_guild_configs(guild_id) ON DELETE CASCADE` |
| `role_id` | `BIGINT` | `NOT NULL` |
| `role_name` | `TEXT` | `NOT NULL`, `CHECK (char_length(role_name) >= 1)` (cached display fallback) |
| `price` | `BIGINT` | `NOT NULL`, `CHECK (price > 0 AND price <= 1000000000000000000)` |
| `created_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| `updated_at` | `TIMESTAMPTZ` | `NOT NULL DEFAULT now()` |
| **PK** | | `PRIMARY KEY (guild_id, role_id)` (covers `guild_id` FK) |

### 2.2 Indexes

| Index Name | Table | Definition | Purpose |
| --- | --- | --- | --- |
| `idx_economy_accounts_leaderboard` | `economy_accounts` | `(guild_id, is_infinite DESC, balance DESC, user_id ASC)` | Fast guild rank lookup & top-N leaderboards |
| `idx_economy_accounts_marriage_id` | `economy_accounts` | `(marriage_id) WHERE marriage_id IS NOT NULL` | Indexed FK for `ON DELETE SET NULL` cascade & partner lookups |
| `idx_economy_marriages_guild_user_a` | `economy_marriages` | `(guild_id, user_a_id)` | Covers `guild_id` FK & partner lookups |
| `idx_economy_marriages_guild_user_b` | `economy_marriages` | `(guild_id, user_b_id)` | Fast partner lookup by `user_b_id` |
| `idx_economy_shop_items_guild_price` | `economy_shop_items` | `(guild_id, price DESC, role_id ASC)` | Sorted shop listing (`shop` & `open_case` max-price prize) |

### 2.3 Migration Requirements
- Generate via `alembic revision --autogenerate -m "add economy tables"` after setting `target_metadata = Base.metadata` in `alembic/env.py`.
- Verify full reversible `downgrade()` dropping tables in FK-safe order (`economy_accounts`, `economy_marriages`, `economy_shop_items`, `economy_disabled_channels`, `economy_guild_configs`).
- Verify round-trip: `alembic upgrade head && alembic downgrade -1 && alembic upgrade head`.

---

## 3. Concurrency Control Strategy

All transactions remain strictly short — **no Discord API calls or `asyncio.sleep()` occur inside any database transaction.**

| Operation | Strategy | Safety Guarantee |
| --- | --- | --- |
| Account lazy creation | `INSERT ... ON CONFLICT (guild_id, user_id) DO NOTHING` (with guild's `start_balance`) | Atomic upsert; eliminates check-then-insert races |
| `credit_message_reward` / `work` / `claim_daily` | Redis atomic cooldown `SET key 1 EX ttl NX` first -> atomic SQL `UPDATE economy_accounts SET balance = balance + :delta, updated_at = now() WHERE guild_id = :g AND user_id = :u AND NOT is_infinite AND balance + :delta <= :max RETURNING balance` | No double-claim; never overflows `10**18`; cooldown key deleted if DB guard rejects (infinite or near cap) |
| `admin_add_money` | Upsert account -> atomic `UPDATE` with `balance + :amount <= :max` guard (or `SET is_infinite = TRUE, balance = 0`) | Prevents overflow & lost updates |
| `transfer` (`pay`) | Upsert both accounts -> `SELECT ... FROM economy_accounts WHERE guild_id = :g AND user_id IN (:u1, :u2) ORDER BY user_id ASC FOR UPDATE` -> validate balances & caps -> update both rows -> `COMMIT` | Deterministic lock order prevents A->B / B->A deadlocks; eliminates double-spend |
| `play_casino` (`bet`) | Compute random outcome outside DB tx -> upsert account -> `SELECT ... FOR UPDATE` -> verify `balance >= amount` (and `balance + amount <= :max` if won) -> apply `-amount` (loss) or `+amount` (win) -> `COMMIT` | Concurrent bets cannot overdraft balance |
| `marry` | Reaction wait happens in cog *before* DB tx -> upsert both accounts -> `SELECT ... WHERE guild_id = :g AND user_id IN (:u1, :u2) ORDER BY user_id ASC FOR UPDATE` -> verify both `marriage_id IS NULL` and each finite account has `balance >= 2000` -> deduct `2000`, insert `economy_marriages`, set `marriage_id` on both -> `COMMIT` | Deadlock-free; enforces monogamy & fee atomically |
| `divorce` | `SELECT marriage_id FROM economy_accounts WHERE guild_id = :g AND user_id = :u FOR UPDATE` -> `DELETE FROM economy_marriages WHERE id = :mid RETURNING user_a_id, user_b_id` (`ON DELETE SET NULL` clears both accounts) -> `COMMIT` | Atomically divorces both partners |
| `buy_role` / `open_case` | DB tx locks account (`FOR UPDATE`), verifies balance >= price, deducts price, commits -> Cog grants Discord role via Discord API -> if Discord raises `HTTPException`, Cog calls `service.refund_balance(guild_id, user_id, price)` | Never holds DB lock across Discord network I/O; safe compensating refund on Discord failure |
| `sell_role` | Cog verifies role exists in shop & on member -> Cog removes Discord role first -> calls `service.credit_sale(guild_id, user_id, role_id)` (atomic capped credit) | Prevents infinite-money exploit if bot lacks permission to remove the role |

---

## 4. Redis Caching & Cooldown Policy

All keys follow `bot:economy:<entity>:<id>` and set an explicit TTL (`ex=`). Redis is strictly a cache/ephemeral cooldown store; PostgreSQL is the sole source of truth.

| Key Pattern | Value Format | TTL (`ex`) | Read Path | Invalidation / Release Points |
| --- | --- | --- | --- | --- |
| `bot:economy:guild_config:<guild_id>` | JSON: `{enabled, currency_symbol, start_balance, bot_commander_role_id, disabled_channel_ids}` | `300`s (5 min) | Every command & `on_message` | `enable_economy`, `disable_economy`, `update_currency`, `update_start_balance`, `set_bot_commander_role`, `add_disabled_channel`, `remove_disabled_channel` |
| `bot:economy:balance:<guild_id>:<user_id>` | JSON: `{balance, is_infinite}` | `60`s (1 min) | `get_balance` | Every balance-mutating method (`credit_message_reward`, `transfer`, `admin_add_money`, `play_casino`, `work`, `claim_daily`, `marry`, `buy_role`, `sell_role`, `open_case`, `refund_balance`) for every affected user |
| `bot:economy:shop:<guild_id>` | JSON array of `{role_id, role_name, price}` sorted by `price DESC, role_id ASC` | `300`s (5 min) | `list_shop`, `open_case`, `buy_role`, `sell_role` | `add_shop_item`, `edit_shop_item`, `remove_shop_item` |
| `bot:economy:cooldown:msg:<guild_id>:<user_id>` | `"1"` (`SET ... EX 60 NX`) | `60`s | `on_message` | Auto-expires; deleted only if reward rejected due to cap/inf |
| `bot:economy:cooldown:work:<guild_id>:<user_id>` | `"1"` (`SET ... EX 21600 NX`) | `21600`s (6h) | `work` | Auto-expires; deleted if command rejected (disabled/inf/cap) |
| `bot:economy:cooldown:daily:<guild_id>:<user_id>` | `"1"` (`SET ... EX 86400 NX`) | `86400`s (24h) | `claim_daily` | Auto-expires; deleted if command rejected (disabled/inf/cap) |

---

## 5. Layer Interfaces (Strict Boundaries)

- `src/services/` and `src/repositories/` will have **zero `discord.py` imports**.
- `src/bot/cogs/economy.py` will have **zero SQLAlchemy, `asyncpg`, `redis`, or JSON file imports**.

### 5.1 DTOs & Domain Errors (`src/services/economy_dtos.py`)
Plain frozen `@dataclass(slots=True)` DTOs:
- `GuildEconomyConfigDTO(guild_id: int, enabled: bool, currency_symbol: str, start_balance: int, bot_commander_role_id: int | None, disabled_channel_ids: frozenset[int])`
- `BalanceDTO(guild_id: int, user_id: int, balance: int, is_infinite: bool, rank: int, currency_symbol: str)`
- `ProfileDTO(guild_id: int, user_id: int, balance: int, is_infinite: bool, spouse_user_id: int | None, currency_symbol: str)`
- `ShopItemDTO(guild_id: int, role_id: int, role_name: str, price: int)`
- `TransferResultDTO(sender_id: int, recipient_id: int, amount: int | None, transferred_all: bool, transferred_infinite: bool, currency_symbol: str)`
- `CasinoResultDTO(won: bool, amount: int, payout: int, new_balance: int, is_infinite: bool, currency_symbol: str)`
- `RewardResultDTO(reward: int, new_balance: int, currency_symbol: str)`
- `CaseResultDTO(cost: int, won_item: ShopItemDTO | None, currency_symbol: str)`
- `PurchaseResultDTO(item: ShopItemDTO, charged: int, currency_symbol: str)`
- `SaleResultDTO(item: ShopItemDTO, credited: int, capped: bool, currency_symbol: str)`
- `DivorceResultDTO(user_id: int, former_spouse_id: int)`

Typed domain exceptions (`EconomyError` hierarchy):
- `EconomyDisabledError`
- `CooldownActiveError(retry_after_seconds: int)`
- `InsufficientFundsError(required: int, currency_symbol: str)`
- `BalanceLimitExceededError(currency_symbol: str)`
- `InvalidAmountError(reason: str)`
- `InfiniteBalanceNotAllowedError`
- `SelfActionError`
- `AlreadyMarriedError`
- `NotMarriedError`
- `ShopItemNotFoundError(role_name: str)`
- `InsufficientShopItemsError`
- `PermissionDeniedError(required_role_id: int | None)`

### 5.2 Repository (`src/repositories/economy_repository.py`)
Uses `async_sessionmaker[AsyncSession]` and parameterized SQLAlchemy 2.0 async queries:
- `get_guild_config(guild_id: int) -> GuildEconomyConfigDTO | None`
- `upsert_guild_config(guild_id: int, *, enabled: bool | None = None, currency_symbol: str | None = None, start_balance: int | None = None, bot_commander_role_id: int | None = ..., ...) -> GuildEconomyConfigDTO`
- `add_disabled_channel(guild_id: int, channel_id: int) -> None`
- `remove_disabled_channel(guild_id: int, channel_id: int) -> None`
- `get_or_create_account(guild_id: int, user_id: int, start_balance: int) -> tuple[int, bool]`
- `get_account_rank(guild_id: int, user_id: int) -> int` (single SQL count query using `idx_economy_accounts_leaderboard`)
- `get_profile(guild_id: int, user_id: int, start_balance: int) -> tuple[int, bool, int | None]` (single `LEFT JOIN economy_marriages`, no N+1)
- `atomic_credit(guild_id: int, user_id: int, amount: int, start_balance: int, max_balance: int) -> tuple[bool, int, bool]` (returns `(applied, new_balance, is_infinite)`)
- `set_infinite_balance(guild_id: int, user_id: int, start_balance: int) -> None`
- `transfer_balance(guild_id: int, sender_id: int, recipient_id: int, amount: int | None, transfer_all: bool, transfer_inf: bool, start_balance: int, max_balance: int) -> tuple[int | None, bool, bool]`
- `apply_casino_bet(guild_id: int, user_id: int, amount: int, won: bool, start_balance: int, max_balance: int) -> tuple[int, bool]`
- `create_marriage(guild_id: int, user_a_id: int, user_b_id: int, fee: int, start_balance: int) -> None`
- `delete_marriage_by_user(guild_id: int, user_id: int) -> int | None` (returns former spouse ID)
- `list_shop_items(guild_id: int) -> list[ShopItemDTO]`
- `get_shop_item(guild_id: int, role_id: int) -> ShopItemDTO | None`
- `upsert_shop_item(guild_id: int, role_id: int, role_name: str, price: int) -> ShopItemDTO`
- `update_shop_item_price(guild_id: int, role_id: int, role_name: str, price: int) -> ShopItemDTO | None`
- `delete_shop_item(guild_id: int, role_id: int) -> bool`
- `debit_if_sufficient(guild_id: int, user_id: int, amount: int, start_balance: int) -> tuple[int, bool]` (used by `buy_role` and `open_case`)

### 5.3 Cache (`src/repositories/economy_cache.py`)
Wraps `redis.asyncio.Redis`:
- `get_guild_config(guild_id: int) -> GuildEconomyConfigDTO | None`
- `set_guild_config(config: GuildEconomyConfigDTO, ttl: int = 300) -> None`
- `invalidate_guild_config(guild_id: int) -> None`
- `get_balance(guild_id: int, user_id: int) -> tuple[int, bool] | None`
- `set_balance(guild_id: int, user_id: int, balance: int, is_infinite: bool, ttl: int = 60) -> None`
- `invalidate_balance(guild_id: int, *user_ids: int) -> None`
- `get_shop(guild_id: int) -> list[ShopItemDTO] | None`
- `set_shop(guild_id: int, items: list[ShopItemDTO], ttl: int = 300) -> None`
- `invalidate_shop(guild_id: int) -> None`
- `acquire_cooldown(action: str, guild_id: int, user_id: int, ttl_seconds: int) -> tuple[bool, int]` (`SET ... NX EX`, returning `(acquired, remaining_ttl)`)
- `release_cooldown(action: str, guild_id: int, user_id: int) -> None`

### 5.4 Service (`src/services/economy_service.py`)
Injected with `EconomyRepository` and `EconomyCache`:
- Guild config management (also ready for future `customization.py` migration):
  - `get_guild_config(guild_id: int) -> GuildEconomyConfigDTO`
  - `enable_economy(guild_id: int) -> GuildEconomyConfigDTO`
  - `disable_economy(guild_id: int) -> GuildEconomyConfigDTO`
  - `set_currency(guild_id: int, symbol: str) -> GuildEconomyConfigDTO`
  - `set_start_balance(guild_id: int, amount: int) -> GuildEconomyConfigDTO`
  - `disable_money_channel(guild_id: int, channel_id: int) -> GuildEconomyConfigDTO`
  - `set_bot_commander_role(guild_id: int, role_id: int | None) -> GuildEconomyConfigDTO`
  - `check_admin_access(guild_id: int, *, has_manage_guild: bool, user_role_ids: set[int]) -> GuildEconomyConfigDTO`
- Economy domain operations:
  - `award_message_reward(guild_id: int, channel_id: int, user_id: int) -> int | None`
  - `get_balance(guild_id: int, user_id: int) -> BalanceDTO`
  - `get_profile(guild_id: int, user_id: int) -> ProfileDTO`
  - `transfer(guild_id: int, sender_id: int, recipient_id: int, raw_amount: str) -> TransferResultDTO`
  - `admin_add_money(guild_id: int, target_id: int, raw_amount: str, *, has_manage_guild: bool, actor_role_ids: set[int]) -> tuple[int | None, str]`
  - `play_casino(guild_id: int, user_id: int, amount: int, raw_slot: str) -> CasinoResultDTO`
  - `work(guild_id: int, user_id: int) -> RewardResultDTO`
  - `claim_daily(guild_id: int, user_id: int) -> RewardResultDTO`
  - `marry(guild_id: int, proposer_id: int, target_id: int) -> str` (returns currency symbol)
  - `divorce(guild_id: int, user_id: int) -> DivorceResultDTO`
  - `add_shop_item(guild_id: int, role_id: int, role_name: str, price: int, *, has_manage_guild: bool, actor_role_ids: set[int]) -> tuple[ShopItemDTO, str]`
  - `edit_shop_item(guild_id: int, role_id: int, role_name: str, price: int, *, has_manage_guild: bool, actor_role_ids: set[int]) -> tuple[ShopItemDTO, str]`
  - `remove_shop_item(guild_id: int, role_id: int, role_name: str, *, has_manage_guild: bool, actor_role_ids: set[int]) -> None`
  - `list_shop(guild_id: int) -> tuple[list[ShopItemDTO], str]`
  - `purchase_role(guild_id: int, user_id: int, role_id: int, role_name: str) -> PurchaseResultDTO`
  - `sell_role(guild_id: int, user_id: int, role_id: int, role_name: str) -> SaleResultDTO`
  - `open_case(guild_id: int, user_id: int) -> CaseResultDTO`
  - `refund_balance(guild_id: int, user_id: int, amount: int) -> None`

### 5.5 Cog & Bot Container (`src/bot/container.py`, `src/bot/cogs/economy.py`)
- `BotContainer` holds `engine`, `session_factory`, `redis`, `economy_service` (constructed from `DATABASE_URL` and `REDIS_URL`, with `close()` for graceful shutdown).
- `EconomyCog(commands.Cog)` takes `(bot, economy_service: EconomyService)` via DI, parses Discord arguments/permissions, invokes `economy_service`, formats embeds, and handles Discord role operations with compensating refund on `discord.HTTPException`.
- `setup(bot)` resolves `bot.container.economy_service` (or initializes a container if absent) and registers `EconomyCog`.

---

## 6. Test Plan (`tests/test_economy.py`)

Tests run against the isolated Docker `test` profile (`postgres-test` on `127.0.0.1:5433` and `redis-test` on `127.0.0.1:6380`, or via `TEST_DATABASE_URL` / `TEST_REDIS_URL` env overrides), with full Alembic schema applied and clean table/key isolation per test:

1. **Architecture & Static Guardrails:**
   - Assert `src/services/economy_*.py` and `src/repositories/economy_*.py` never import `discord`.
   - Assert `src/bot/cogs/economy.py` never imports `sqlalchemy`, `asyncpg`, `redis`, or `json` / `LEGACY_DATA_FILE`.
2. **CRUD & Business Logic against PostgreSQL:**
   - Guild config enable/disable, currency, start balance, disabled channels.
   - Balance auto-initialization with `start_balance`, 1-based ranking (including `is_infinite` users ranked above finite users).
   - `transfer` (`pay`): normal finite transfer, `'all'`, infinite -> finite, infinite -> `'inf'`, self-transfer rejection, insufficient funds rejection, `10**18` overflow guard.
   - `admin_add_money`: permission check (`manage_guild` vs `bot_commander_role_id`), finite & `'inf'`.
   - `play_casino`: Russian and English slot aliases, win/loss accounting, insufficient funds, `> 10**18 // 2` rejection.
   - `work` & `claim_daily`: reward crediting, Redis cooldown enforcement with remaining TTL, cooldown release when rejected (economy disabled / infinite / cap).
   - `award_message_reward`: disabled channel skip, 60s Redis cooldown skip, normal reward.
   - `marry` & `divorce`: deducts `2000` from finite partners, skips deduction for infinite partner, blocks marrying if either is already married, `divorce` clears **both** partners atomically, `get_profile` returns spouse ID before divorce and `None` after.
   - Shop (`add`, `edit`, `remove`, `list`, `purchase_role`, `sell_role`, `open_case`, `refund_balance`): CRUD, price validation, insufficient shop items for case, case cost deduction and prize selection.
3. **Redis Cache Hit & Invalidation Tests:**
   - Verify `bot:economy:guild_config:<gid>`, `bot:economy:balance:<gid>:<uid>`, and `bot:economy:shop:<gid>` are populated with positive TTL (`> 0`) on read.
   - Verify cache hits serve data without hitting DB (using mock/spy or direct Redis inspection).
   - Verify every write invalidates the corresponding Redis key(s), and subsequent reads reflect updated PostgreSQL state.
4. **Concurrency & Race-Condition Tests:**
   - **Double-spend prevention:** Fire 20 concurrent `transfer` calls of `100` from a user with balance `500` via `asyncio.gather(..., return_exceptions=True)` -> assert exactly 5 succeed, 15 fail with `InsufficientFundsError`, sender balance is `0`, recipient balance is `500`.
   - **Deadlock freedom:** Fire concurrent bidirectional transfers `A -> B` and `B -> A` simultaneously -> assert zero Postgres deadlocks and total currency conservation (`balance_A + balance_B == initial_total`).
   - **Concurrent `work` / `claim_daily`:** Fire 10 concurrent `work()` calls for the same user -> assert exactly 1 succeeds and 9 fail with `CooldownActiveError`.
   - **Concurrent `marry`:** Fire concurrent `marry(A, B)` and `marry(A, C)` -> assert at most 1 succeeds and `A` ends up in exactly one valid marriage.
5. **Migration & Lint Verification:**
   - `alembic upgrade head && alembic downgrade -1 && alembic upgrade head`
   - `ruff check src tests`
   - `pytest -v tests/test_economy.py tests/test_structure.py`

---

## 7. Out-of-Scope Follow-Ups

- Migrate `src/bot/cogs/customization.py` (`enable`/`disable economy`, `валюта`, `setstartbalance`, `disablemoneychannels`, `bot-commander-role`) to call `EconomyService` (the service methods are included in this spec to make that follow-up trivial).
- Migrate `src/bot/cogs/promo.py`, `src/bot/cogs/lvl.py`, `src/bot/cogs/logs.py`, and `src/bot/cogs/useful.py` off `data/all_data.json`.
- Upgrade `src/bot/main.py` to full `discord.py` 2.x `commands.Bot` subclass with `async def setup_hook` and `discord.Intents`.
