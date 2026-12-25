from __future__ import annotations

import ast
import asyncio
import os
import random
from collections.abc import AsyncIterator
from pathlib import Path
from unittest.mock import AsyncMock

import pytest
import pytest_asyncio
from alembic.config import Config as AlembicConfig
from redis.asyncio import Redis
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from alembic import command as alembic_command
from src.bot.paths import PROJECT_ROOT
from src.repositories.database import create_engine, create_session_factory
from src.repositories.economy_cache import EconomyCache
from src.repositories.economy_repository import EconomyRepository
from src.repositories.models.economy import MAX_BALANCE
from src.repositories.redis_client import create_redis_client
from src.services.economy_dtos import (
    AlreadyMarriedError,
    BalanceLimitExceededError,
    CooldownActiveError,
    EconomyDisabledError,
    InfiniteBalanceNotAllowedError,
    InsufficientFundsError,
    InsufficientShopItemsError,
    InvalidAmountError,
    NotMarriedError,
    PermissionDeniedError,
    SelfActionError,
    ShopItemNotFoundError,
)
from src.services.economy_service import CASE_PRICE, MARRIAGE_FEE, EconomyService

TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql+asyncpg://test_user:test_password@127.0.0.1:5433/test_db",
)
TEST_REDIS_URL = os.getenv("TEST_REDIS_URL", "redis://127.0.0.1:6380/0")


def _extract_imports(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                modules.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module)
    return modules


def test_layer_boundaries() -> None:
    repo_files = [
        PROJECT_ROOT / "src" / "repositories" / "economy_repository.py",
        PROJECT_ROOT / "src" / "repositories" / "economy_cache.py",
        PROJECT_ROOT / "src" / "repositories" / "economy_types.py",
        PROJECT_ROOT / "src" / "repositories" / "models" / "economy.py",
    ]
    for path in repo_files:
        imports = _extract_imports(path)
        assert not any(m == "discord" or m.startswith("discord.") for m in imports), path
        assert not any(m.startswith("src.services") for m in imports), path

    service_files = [
        PROJECT_ROOT / "src" / "services" / "economy_dtos.py",
        PROJECT_ROOT / "src" / "services" / "economy_service.py",
    ]
    for path in service_files:
        imports = _extract_imports(path)
        assert not any(m == "discord" or m.startswith("discord.") for m in imports), path

    cog_path = PROJECT_ROOT / "src" / "bot" / "cogs" / "economy.py"
    cog_imports = _extract_imports(cog_path)
    forbidden = ("sqlalchemy", "asyncpg", "redis", "json", "src.repositories", "src.bot.paths")
    for bad in forbidden:
        assert not any(m == bad or m.startswith(f"{bad}.") for m in cog_imports), bad


@pytest.fixture(scope="session")
def apply_test_migrations() -> None:
    previous_url = os.environ.get("DATABASE_URL")
    os.environ["DATABASE_URL"] = TEST_DATABASE_URL
    try:
        alembic_cfg = AlembicConfig(str(PROJECT_ROOT / "alembic.ini"))
        alembic_command.upgrade(alembic_cfg, "head")
    finally:
        if previous_url is None:
            os.environ.pop("DATABASE_URL", None)
        else:
            os.environ["DATABASE_URL"] = previous_url


@pytest_asyncio.fixture
async def db_engine(apply_test_migrations: None) -> AsyncIterator[AsyncEngine]:
    engine = create_engine(TEST_DATABASE_URL, pool_size=20, max_overflow=20)
    try:
        async with engine.begin() as conn:
            await conn.execute(
                text(
                    "TRUNCATE TABLE "
                    "economy_accounts, "
                    "economy_marriages, "
                    "economy_shop_items, "
                    "economy_disabled_channels, "
                    "economy_guild_configs "
                    "RESTART IDENTITY CASCADE"
                )
            )
        yield engine
    finally:
        await engine.dispose()


@pytest_asyncio.fixture
async def redis_client() -> AsyncIterator[Redis]:
    client = create_redis_client(TEST_REDIS_URL)
    try:
        await client.flushdb()
        yield client
    finally:
        await client.flushdb()
        await client.aclose()


@pytest.fixture
def session_factory(db_engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
    return create_session_factory(db_engine)


@pytest.fixture
def economy_repo(session_factory: async_sessionmaker[AsyncSession]) -> EconomyRepository:
    return EconomyRepository(session_factory)


@pytest.fixture
def economy_cache(redis_client: Redis) -> EconomyCache:
    return EconomyCache(redis_client)


@pytest.fixture
def economy_service(
    economy_repo: EconomyRepository,
    economy_cache: EconomyCache,
) -> EconomyService:
    return EconomyService(economy_repo, economy_cache, rng=random.Random(42))


async def test_guild_config_and_disabled_gate(economy_service: EconomyService) -> None:
    guild_id = 1001
    with pytest.raises(EconomyDisabledError):
        await economy_service.get_balance(guild_id, 10)

    cfg = await economy_service.enable_economy(guild_id)
    assert cfg.enabled is True
    assert cfg.currency_symbol == "💎"
    assert cfg.start_balance == 0

    cfg = await economy_service.set_currency(guild_id, "🪙")
    assert cfg.currency_symbol == "🪙"

    cfg = await economy_service.set_start_balance(guild_id, 250)
    assert cfg.start_balance == 250

    cfg = await economy_service.set_bot_commander_role(guild_id, 999)
    assert cfg.bot_commander_role_id == 999

    cfg = await economy_service.disable_money_channel(guild_id, 555)
    assert 555 in cfg.disabled_channel_ids

    cfg = await economy_service.enable_money_channel(guild_id, 555)
    assert 555 not in cfg.disabled_channel_ids

    await economy_service.disable_economy(guild_id)
    with pytest.raises(EconomyDisabledError):
        await economy_service.get_balance(guild_id, 10)


async def test_balance_auto_init_and_ranking(economy_service: EconomyService) -> None:
    guild_id = 1002
    await economy_service.enable_economy(guild_id)
    await economy_service.set_start_balance(guild_id, 100)

    bal_a = await economy_service.get_balance(guild_id, 1)
    assert bal_a.balance == 100
    assert bal_a.is_infinite is False
    assert bal_a.rank == 1

    await economy_service.admin_add_money(
        guild_id,
        2,
        "500",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    await economy_service.admin_add_money(
        guild_id,
        3,
        "inf",
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    bal_3 = await economy_service.get_balance(guild_id, 3)
    bal_2 = await economy_service.get_balance(guild_id, 2)
    bal_1 = await economy_service.get_balance(guild_id, 1)
    assert bal_3.is_infinite is True and bal_3.rank == 1 and bal_3.display_balance == "inf"
    assert bal_2.balance == 600 and bal_2.rank == 2
    assert bal_1.balance == 100 and bal_1.rank == 3


async def test_transfer_scenarios(economy_service: EconomyService) -> None:
    guild_id = 1003
    await economy_service.enable_economy(guild_id)
    await economy_service.admin_add_money(
        guild_id,
        1,
        "1000",
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    with pytest.raises(SelfActionError):
        await economy_service.transfer(guild_id, 1, 1, "100")

    with pytest.raises(InvalidAmountError):
        await economy_service.transfer(guild_id, 1, 2, "-5")

    with pytest.raises(InvalidAmountError):
        await economy_service.transfer(guild_id, 1, 2, "not-a-number")

    with pytest.raises(InsufficientFundsError):
        await economy_service.transfer(guild_id, 1, 2, "5000")

    res = await economy_service.transfer(guild_id, 1, 2, "300")
    assert res.amount == 300 and not res.transferred_all
    assert (await economy_service.get_balance(guild_id, 1)).balance == 700
    assert (await economy_service.get_balance(guild_id, 2)).balance == 300

    res_all = await economy_service.transfer(guild_id, 1, 2, "всё")
    assert res_all.transferred_all is True and res_all.amount == 700
    assert (await economy_service.get_balance(guild_id, 1)).balance == 0
    assert (await economy_service.get_balance(guild_id, 2)).balance == 1000

    # Cap overflow check
    await economy_service.admin_add_money(
        guild_id,
        3,
        str(MAX_BALANCE),
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    with pytest.raises(BalanceLimitExceededError):
        await economy_service.transfer(guild_id, 2, 3, "1")

    # Infinite sender transfers finite amount then transfers infinity
    await economy_service.admin_add_money(
        guild_id,
        10,
        "inf",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    res_inf_fin = await economy_service.transfer(guild_id, 10, 11, "250")
    assert res_inf_fin.amount == 250 and not res_inf_fin.transferred_infinite
    assert (await economy_service.get_balance(guild_id, 10)).is_infinite is True
    assert (await economy_service.get_balance(guild_id, 11)).balance == 250

    res_inf_all = await economy_service.transfer(guild_id, 10, 11, "inf")
    assert res_inf_all.transferred_infinite is True
    bal_10 = await economy_service.get_balance(guild_id, 10)
    bal_11 = await economy_service.get_balance(guild_id, 11)
    assert bal_10.is_infinite is False and bal_10.balance == 0
    assert bal_11.is_infinite is True


async def test_admin_permissions(economy_service: EconomyService) -> None:
    guild_id = 1004
    await economy_service.enable_economy(guild_id)
    await economy_service.set_bot_commander_role(guild_id, 777)

    with pytest.raises(PermissionDeniedError) as exc_info:
        await economy_service.admin_add_money(
            guild_id,
            1,
            "100",
            has_manage_guild=False,
            actor_role_ids={111},
        )
    assert exc_info.value.required_role_id == 777

    credited, _ = await economy_service.admin_add_money(
        guild_id,
        1,
        "100",
        has_manage_guild=False,
        actor_role_ids={777},
    )
    assert credited == 100


async def test_casino_win_loss_and_localized_slots(
    economy_repo: EconomyRepository,
    economy_cache: EconomyCache,
) -> None:
    class FixedRng(random.Random):
        def __init__(self, outcome: str) -> None:
            super().__init__(0)
            self._outcome = outcome

        def choice(self, seq):  # type: ignore[override]
            return self._outcome

    guild_id = 1005
    win_service = EconomyService(economy_repo, economy_cache, rng=FixedRng("red"))
    lose_service = EconomyService(economy_repo, economy_cache, rng=FixedRng("black"))

    await win_service.enable_economy(guild_id)
    await win_service.admin_add_money(
        guild_id,
        1,
        "500",
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    with pytest.raises(InvalidAmountError):
        await win_service.play_casino(guild_id, 1, 100, "green")

    with pytest.raises(InvalidAmountError):
        await win_service.play_casino(guild_id, 1, (MAX_BALANCE // 2) + 1, "red")

    win_res = await win_service.play_casino(guild_id, 1, 200, "красный")
    assert win_res.won is True and win_res.payout == 400 and win_res.new_balance == 700

    lose_res = await lose_service.play_casino(guild_id, 1, 300, "красное")
    assert lose_res.won is False and lose_res.payout == 0 and lose_res.new_balance == 400

    with pytest.raises(InsufficientFundsError):
        await lose_service.play_casino(guild_id, 1, 500, "black")


async def test_work_daily_and_message_cooldowns(
    economy_service: EconomyService,
    redis_client: Redis,
) -> None:
    guild_id = 1006
    await economy_service.enable_economy(guild_id)
    await economy_service.disable_money_channel(guild_id, 900)

    # Disabled channel yields no reward
    assert await economy_service.award_message_reward(guild_id, 900, 1) is None

    # Normal channel awards once, then blocked by 60s Redis cooldown
    msg_reward = await economy_service.award_message_reward(guild_id, 901, 1)
    assert msg_reward is not None and 15 <= msg_reward <= 25
    assert await economy_service.award_message_reward(guild_id, 901, 1) is None
    msg_ttl = await redis_client.ttl(EconomyCache.cooldown_key("msg", guild_id, 1))
    assert 1 <= msg_ttl <= 60

    # Work & daily cooldown enforcement
    work_res = await economy_service.work(guild_id, 1)
    assert 100 <= work_res.reward <= 1000
    with pytest.raises(CooldownActiveError) as work_cd:
        await economy_service.work(guild_id, 1)
    assert work_cd.value.retry_after_seconds > 0

    daily_res = await economy_service.claim_daily(guild_id, 1)
    assert 1000 <= daily_res.reward <= 10000
    with pytest.raises(CooldownActiveError) as daily_cd:
        await economy_service.claim_daily(guild_id, 1)
    assert daily_cd.value.retry_after_seconds > 0

    # Infinite user rejected AND cooldown key released immediately
    await economy_service.admin_add_money(
        guild_id,
        2,
        "inf",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    with pytest.raises(InfiniteBalanceNotAllowedError):
        await economy_service.work(guild_id, 2)
    assert await redis_client.exists(EconomyCache.cooldown_key("work", guild_id, 2)) == 0


async def test_marry_profile_and_atomic_divorce(economy_service: EconomyService) -> None:
    guild_id = 1007
    await economy_service.enable_economy(guild_id)

    with pytest.raises(InsufficientFundsError):
        await economy_service.marry(guild_id, 1, 2)

    await economy_service.admin_add_money(
        guild_id,
        1,
        str(MARRIAGE_FEE + 500),
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    await economy_service.admin_add_money(
        guild_id,
        2,
        str(MARRIAGE_FEE + 100),
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    await economy_service.marry(guild_id, 1, 2)
    assert (await economy_service.get_balance(guild_id, 1)).balance == 500
    assert (await economy_service.get_balance(guild_id, 2)).balance == 100

    p1 = await economy_service.get_profile(guild_id, 1)
    p2 = await economy_service.get_profile(guild_id, 2)
    assert p1.spouse_user_id == 2
    assert p2.spouse_user_id == 1

    await economy_service.admin_add_money(
        guild_id,
        3,
        "5000",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    with pytest.raises(AlreadyMarriedError):
        await economy_service.marry(guild_id, 1, 3)

    divorce_res = await economy_service.divorce(guild_id, 2)
    assert divorce_res.former_spouse_id == 1

    # Both partners are cleanly divorced
    assert (await economy_service.get_profile(guild_id, 1)).spouse_user_id is None
    assert (await economy_service.get_profile(guild_id, 2)).spouse_user_id is None

    with pytest.raises(NotMarriedError):
        await economy_service.divorce(guild_id, 1)


async def test_shop_purchase_sell_case_and_refund(economy_service: EconomyService) -> None:
    guild_id = 1008
    await economy_service.enable_economy(guild_id)

    item1, _ = await economy_service.add_shop_item(
        guild_id,
        101,
        "VIP",
        5000,
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    assert item1.price == 5000

    with pytest.raises(InsufficientShopItemsError):
        await economy_service.open_case(guild_id, 1)

    await economy_service.add_shop_item(
        guild_id,
        102,
        "Legend",
        20000,
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    await economy_service.edit_shop_item(
        guild_id,
        101,
        "VIP+",
        7000,
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    items, _ = await economy_service.list_shop(guild_id)
    assert [(i.role_id, i.price) for i in items] == [(102, 20000), (101, 7000)]

    await economy_service.admin_add_money(
        guild_id,
        1,
        str(CASE_PRICE + 7000),
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    purchase = await economy_service.purchase_role(guild_id, 1, 101, "VIP+")
    assert purchase.charged == 7000
    assert (await economy_service.get_balance(guild_id, 1)).balance == CASE_PRICE

    # Refund path (e.g. if Discord add_roles fails)
    await economy_service.refund_balance(guild_id, 1, 7000)
    assert (await economy_service.get_balance(guild_id, 1)).balance == CASE_PRICE + 7000

    # Sell role credits item price
    sale = await economy_service.sell_role(guild_id, 1, 101, "VIP+")
    assert sale.credited == 7000 and not sale.capped
    assert (await economy_service.get_balance(guild_id, 1)).balance == CASE_PRICE + 14000

    # Open case deducts CASE_PRICE
    case_res = await economy_service.open_case(guild_id, 1)
    assert case_res.charged == CASE_PRICE
    assert (await economy_service.get_balance(guild_id, 1)).balance == 14000

    await economy_service.remove_shop_item(
        guild_id,
        101,
        "VIP+",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    with pytest.raises(ShopItemNotFoundError):
        await economy_service.get_shop_item(guild_id, 101, "VIP+")


async def test_redis_cache_hits_ttls_and_invalidation(
    economy_repo: EconomyRepository,
    economy_cache: EconomyCache,
    redis_client: Redis,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    guild_id = 1009
    service = EconomyService(economy_repo, economy_cache)
    await service.enable_economy(guild_id)
    await service.add_shop_item(
        guild_id,
        501,
        "Gold",
        1000,
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    # First reads populate Redis with explicit TTLs
    await service.get_guild_config(guild_id)
    await service.get_balance(guild_id, 1)
    await service.list_shop(guild_id)

    cfg_key = EconomyCache.guild_config_key(guild_id)
    bal_key = EconomyCache.balance_key(guild_id, 1)
    shop_key = EconomyCache.shop_key(guild_id)

    assert await redis_client.ttl(cfg_key) > 0
    assert await redis_client.ttl(bal_key) > 0
    assert await redis_client.ttl(shop_key) > 0

    # Spy on repository reads: cached reads must NOT touch PostgreSQL
    cfg_spy = AsyncMock(side_effect=economy_repo.get_guild_config)
    acct_spy = AsyncMock(side_effect=economy_repo.get_or_create_account)
    shop_spy = AsyncMock(side_effect=economy_repo.list_shop_items)
    monkeypatch.setattr(economy_repo, "get_guild_config", cfg_spy)
    monkeypatch.setattr(economy_repo, "get_or_create_account", acct_spy)
    monkeypatch.setattr(economy_repo, "list_shop_items", shop_spy)

    assert (await service.get_guild_config(guild_id)).enabled is True
    assert (await service.get_balance(guild_id, 1)).balance == 0
    items, _ = await service.list_shop(guild_id)
    assert len(items) == 1

    assert cfg_spy.await_count == 0
    assert acct_spy.await_count == 0
    assert shop_spy.await_count == 0

    # Writes invalidate corresponding Redis keys immediately
    await service.set_currency(guild_id, "⭐")
    assert await redis_client.exists(cfg_key) == 0

    await service.admin_add_money(
        guild_id,
        1,
        "400",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    assert await redis_client.exists(bal_key) == 0

    await service.edit_shop_item(
        guild_id,
        501,
        "Gold",
        2500,
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    assert await redis_client.exists(shop_key) == 0

    # Subsequent reads reflect updated PostgreSQL state
    assert (await service.get_guild_config(guild_id)).currency_symbol == "⭐"
    assert (await service.get_balance(guild_id, 1)).balance == 400
    updated_items, _ = await service.list_shop(guild_id)
    assert updated_items[0].price == 2500


async def test_concurrent_transfers_no_double_spend(economy_service: EconomyService) -> None:
    guild_id = 2001
    await economy_service.enable_economy(guild_id)
    await economy_service.admin_add_money(
        guild_id,
        1,
        "500",
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    results = await asyncio.gather(
        *(economy_service.transfer(guild_id, 1, 2, "100") for _ in range(20)),
        return_exceptions=True,
    )
    successes = [r for r in results if not isinstance(r, BaseException)]
    failures = [r for r in results if isinstance(r, InsufficientFundsError)]

    assert len(successes) == 5
    assert len(failures) == 15
    assert (await economy_service.get_balance(guild_id, 1)).balance == 0
    assert (await economy_service.get_balance(guild_id, 2)).balance == 500


async def test_concurrent_bidirectional_transfers_no_deadlock(
    economy_service: EconomyService,
) -> None:
    guild_id = 2002
    await economy_service.enable_economy(guild_id)
    await economy_service.admin_add_money(
        guild_id,
        1,
        "1000",
        has_manage_guild=True,
        actor_role_ids=set(),
    )
    await economy_service.admin_add_money(
        guild_id,
        2,
        "1000",
        has_manage_guild=True,
        actor_role_ids=set(),
    )

    tasks = [economy_service.transfer(guild_id, 1, 2, "10") for _ in range(20)] + [
        economy_service.transfer(guild_id, 2, 1, "10") for _ in range(20)
    ]
    results = await asyncio.gather(*tasks)
    assert len(results) == 40

    bal_1 = (await economy_service.get_balance(guild_id, 1)).balance
    bal_2 = (await economy_service.get_balance(guild_id, 2)).balance
    assert bal_1 + bal_2 == 2000


async def test_concurrent_work_single_winner(economy_service: EconomyService) -> None:
    guild_id = 2003
    await economy_service.enable_economy(guild_id)

    results = await asyncio.gather(
        *(economy_service.work(guild_id, 1) for _ in range(10)),
        return_exceptions=True,
    )
    successes = [r for r in results if not isinstance(r, BaseException)]
    cooldowns = [r for r in results if isinstance(r, CooldownActiveError)]

    assert len(successes) == 1
    assert len(cooldowns) == 9


async def test_concurrent_marry_enforces_monogamy(economy_service: EconomyService) -> None:
    guild_id = 2004
    await economy_service.enable_economy(guild_id)
    for uid in (1, 2, 3):
        await economy_service.admin_add_money(
            guild_id,
            uid,
            "10000",
            has_manage_guild=True,
            actor_role_ids=set(),
        )

    results = await asyncio.gather(
        economy_service.marry(guild_id, 1, 2),
        economy_service.marry(guild_id, 1, 3),
        return_exceptions=True,
    )
    successes = [r for r in results if not isinstance(r, BaseException)]
    already = [r for r in results if isinstance(r, AlreadyMarriedError)]
    assert len(successes) == 1
    assert len(already) == 1

    p1 = await economy_service.get_profile(guild_id, 1)
    assert p1.spouse_user_id in (2, 3)
    other = 3 if p1.spouse_user_id == 2 else 2
    assert (await economy_service.get_profile(guild_id, other)).spouse_user_id is None
