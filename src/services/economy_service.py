from __future__ import annotations

import random

from src.repositories.economy_cache import EconomyCache
from src.repositories.economy_repository import EconomyRepository
from src.repositories.economy_types import GuildConfigRecord, ShopItemRecord
from src.repositories.models.economy import MAX_BALANCE
from src.services.economy_dtos import (
    AlreadyMarriedError,
    BalanceDTO,
    BalanceLimitExceededError,
    CaseResultDTO,
    CasinoResultDTO,
    CooldownActiveError,
    DivorceResultDTO,
    EconomyDisabledError,
    GuildEconomyConfigDTO,
    InfiniteBalanceNotAllowedError,
    InsufficientFundsError,
    InsufficientShopItemsError,
    InvalidAmountError,
    NotMarriedError,
    PermissionDeniedError,
    ProfileDTO,
    PurchaseResultDTO,
    RewardResultDTO,
    SaleResultDTO,
    SelfActionError,
    ShopItemDTO,
    ShopItemNotFoundError,
    TransferResultDTO,
)

DEFAULT_CURRENCY = "💎"
MESSAGE_COOLDOWN_SECONDS = 60
WORK_COOLDOWN_SECONDS = 21600
DAILY_COOLDOWN_SECONDS = 86400
MARRIAGE_FEE = 2000
CASE_PRICE = 15000

ALL_ALIASES = frozenset({"all", "everything", "every", "всё", "все"})
INF_ALIASES = frozenset({"inf", "infinite", "infinity", "бесконечно", "беск", "инфинити", "инф"})
RED_ALIASES = frozenset({"red", "красный", "красное", "r", "к"})
BLACK_ALIASES = frozenset({"black", "чёрный", "чёрное", "черный", "черное", "b", "ч"})


def _to_config_dto(rec: GuildConfigRecord) -> GuildEconomyConfigDTO:
    return GuildEconomyConfigDTO(
        guild_id=rec.guild_id,
        enabled=rec.enabled,
        currency_symbol=rec.currency_symbol,
        start_balance=rec.start_balance,
        bot_commander_role_id=rec.bot_commander_role_id,
        disabled_channel_ids=rec.disabled_channel_ids,
    )


def _to_shop_dto(rec: ShopItemRecord) -> ShopItemDTO:
    return ShopItemDTO(
        guild_id=rec.guild_id,
        role_id=rec.role_id,
        role_name=rec.role_name,
        price=rec.price,
    )


class EconomyService:
    """Business logic coordinating PostgreSQL persistence and Redis caching."""

    def __init__(
        self,
        repository: EconomyRepository,
        cache: EconomyCache,
        *,
        rng: random.Random | None = None,
    ) -> None:
        self._repo = repository
        self._cache = cache
        self._rng = rng or random.Random()

    async def get_guild_config(self, guild_id: int) -> GuildEconomyConfigDTO:
        cached = await self._cache.get_guild_config(guild_id)
        if cached is not None:
            return _to_config_dto(cached)

        record = await self._repo.get_guild_config(guild_id)
        if record is None:
            record = GuildConfigRecord(
                guild_id=guild_id,
                enabled=False,
                currency_symbol=DEFAULT_CURRENCY,
                start_balance=0,
                bot_commander_role_id=None,
                disabled_channel_ids=frozenset(),
            )
        await self._cache.set_guild_config(record)
        return _to_config_dto(record)

    async def _require_enabled_config(self, guild_id: int) -> GuildEconomyConfigDTO:
        config = await self.get_guild_config(guild_id)
        if not config.enabled:
            raise EconomyDisabledError()
        return config

    @staticmethod
    def _ensure_admin(
        config: GuildEconomyConfigDTO,
        *,
        has_manage_guild: bool,
        actor_role_ids: set[int],
    ) -> None:
        if has_manage_guild:
            return
        if (
            config.bot_commander_role_id is not None
            and config.bot_commander_role_id in actor_role_ids
        ):
            return
        raise PermissionDeniedError(config.bot_commander_role_id)

    async def check_admin_access(
        self,
        guild_id: int,
        *,
        has_manage_guild: bool,
        actor_role_ids: set[int],
    ) -> GuildEconomyConfigDTO:
        config = await self._require_enabled_config(guild_id)
        self._ensure_admin(
            config,
            has_manage_guild=has_manage_guild,
            actor_role_ids=actor_role_ids,
        )
        return config

    async def enable_economy(self, guild_id: int) -> GuildEconomyConfigDTO:
        record = await self._repo.upsert_guild_config(guild_id, enabled=True)
        await self._cache.invalidate_guild_config(guild_id)
        return _to_config_dto(record)

    async def disable_economy(self, guild_id: int) -> GuildEconomyConfigDTO:
        record = await self._repo.upsert_guild_config(guild_id, enabled=False)
        await self._cache.invalidate_guild_config(guild_id)
        return _to_config_dto(record)

    async def set_currency(self, guild_id: int, symbol: str) -> GuildEconomyConfigDTO:
        cleaned = symbol.strip()
        if not (1 <= len(cleaned) <= 64):
            raise InvalidAmountError("currency_length")
        record = await self._repo.upsert_guild_config(guild_id, currency_symbol=cleaned)
        await self._cache.invalidate_guild_config(guild_id)
        return _to_config_dto(record)

    async def set_start_balance(self, guild_id: int, amount: int) -> GuildEconomyConfigDTO:
        if amount < 0 or amount > MAX_BALANCE:
            raise InvalidAmountError("out_of_range")
        record = await self._repo.upsert_guild_config(guild_id, start_balance=amount)
        await self._cache.invalidate_guild_config(guild_id)
        return _to_config_dto(record)

    async def set_bot_commander_role(
        self,
        guild_id: int,
        role_id: int | None,
    ) -> GuildEconomyConfigDTO:
        record = await self._repo.upsert_guild_config(
            guild_id,
            bot_commander_role_id=role_id,
        )
        await self._cache.invalidate_guild_config(guild_id)
        return _to_config_dto(record)

    async def disable_money_channel(
        self,
        guild_id: int,
        channel_id: int,
    ) -> GuildEconomyConfigDTO:
        await self._repo.add_disabled_channel(guild_id, channel_id)
        await self._cache.invalidate_guild_config(guild_id)
        return await self.get_guild_config(guild_id)

    async def enable_money_channel(
        self,
        guild_id: int,
        channel_id: int,
    ) -> GuildEconomyConfigDTO:
        await self._repo.remove_disabled_channel(guild_id, channel_id)
        await self._cache.invalidate_guild_config(guild_id)
        return await self.get_guild_config(guild_id)

    async def award_message_reward(
        self,
        guild_id: int,
        channel_id: int,
        user_id: int,
    ) -> int | None:
        config = await self.get_guild_config(guild_id)
        if not config.enabled or channel_id in config.disabled_channel_ids:
            return None

        acquired, _ = await self._cache.acquire_cooldown(
            "msg",
            guild_id,
            user_id,
            MESSAGE_COOLDOWN_SECONDS,
        )
        if not acquired:
            return None

        reward = self._rng.randint(15, 25)
        outcome = await self._repo.atomic_credit(
            guild_id,
            user_id,
            reward,
            start_balance=config.start_balance,
        )
        if not outcome.applied:
            await self._cache.release_cooldown("msg", guild_id, user_id)
            return None

        await self._cache.invalidate_balance(guild_id, user_id)
        return reward

    async def get_balance(self, guild_id: int, user_id: int) -> BalanceDTO:
        config = await self._require_enabled_config(guild_id)
        cached = await self._cache.get_balance(guild_id, user_id)
        if cached is not None:
            balance, is_infinite = cached
        else:
            account = await self._repo.get_or_create_account(
                guild_id,
                user_id,
                config.start_balance,
            )
            balance, is_infinite = account.balance, account.is_infinite
            await self._cache.set_balance(guild_id, user_id, balance, is_infinite)

        rank = await self._repo.get_account_rank(guild_id, balance, is_infinite)
        return BalanceDTO(
            guild_id=guild_id,
            user_id=user_id,
            balance=balance,
            is_infinite=is_infinite,
            rank=rank,
            currency_symbol=config.currency_symbol,
        )

    async def get_profile(self, guild_id: int, user_id: int) -> ProfileDTO:
        config = await self._require_enabled_config(guild_id)
        profile = await self._repo.get_profile(guild_id, user_id, config.start_balance)
        await self._cache.set_balance(guild_id, user_id, profile.balance, profile.is_infinite)
        return ProfileDTO(
            guild_id=guild_id,
            user_id=user_id,
            balance=profile.balance,
            is_infinite=profile.is_infinite,
            spouse_user_id=profile.spouse_user_id,
            currency_symbol=config.currency_symbol,
        )

    async def transfer(
        self,
        guild_id: int,
        sender_id: int,
        recipient_id: int,
        raw_amount: str,
    ) -> TransferResultDTO:
        config = await self._require_enabled_config(guild_id)
        if sender_id == recipient_id:
            raise SelfActionError()

        normalized = raw_amount.strip().lower()
        transfer_all = normalized in ALL_ALIASES
        transfer_inf = normalized in INF_ALIASES
        parsed_amount: int | None = None

        if not transfer_all and not transfer_inf:
            try:
                parsed_amount = int(normalized)
            except ValueError as exc:
                raise InvalidAmountError("not_integer") from exc
            if parsed_amount <= 0:
                raise InvalidAmountError("must_be_positive")
            if parsed_amount > MAX_BALANCE:
                raise InvalidAmountError("exceeds_max")

        outcome = await self._repo.transfer_balance(
            guild_id,
            sender_id,
            recipient_id,
            amount=parsed_amount,
            transfer_all=transfer_all,
            transfer_inf=transfer_inf,
            start_balance=config.start_balance,
        )
        if outcome.status == "insufficient_funds":
            raise InsufficientFundsError(parsed_amount or 1, config.currency_symbol)
        if outcome.status == "limit_exceeded":
            raise BalanceLimitExceededError(config.currency_symbol)
        if outcome.status == "invalid_infinite":
            raise InvalidAmountError("not_integer")

        await self._cache.invalidate_balance(guild_id, sender_id, recipient_id)
        return TransferResultDTO(
            sender_id=sender_id,
            recipient_id=recipient_id,
            amount=outcome.amount,
            transferred_all=outcome.transferred_all,
            transferred_infinite=outcome.transferred_infinite,
            currency_symbol=config.currency_symbol,
        )

    async def admin_add_money(
        self,
        guild_id: int,
        target_id: int,
        raw_amount: str,
        *,
        has_manage_guild: bool,
        actor_role_ids: set[int],
    ) -> tuple[int | None, str]:
        config = await self.check_admin_access(
            guild_id,
            has_manage_guild=has_manage_guild,
            actor_role_ids=actor_role_ids,
        )
        normalized = raw_amount.strip().lower()
        if normalized in INF_ALIASES:
            await self._repo.set_infinite_balance(guild_id, target_id, config.start_balance)
            await self._cache.invalidate_balance(guild_id, target_id)
            return None, config.currency_symbol

        try:
            amount = int(normalized)
        except ValueError as exc:
            raise InvalidAmountError("not_integer") from exc
        if amount <= 0:
            raise InvalidAmountError("must_be_positive")
        if amount > MAX_BALANCE:
            raise InvalidAmountError("exceeds_max")

        outcome = await self._repo.atomic_credit(
            guild_id,
            target_id,
            amount,
            start_balance=config.start_balance,
        )
        if not outcome.applied and not outcome.is_infinite:
            raise BalanceLimitExceededError(config.currency_symbol)

        await self._cache.invalidate_balance(guild_id, target_id)
        return amount, config.currency_symbol

    async def play_casino(
        self,
        guild_id: int,
        user_id: int,
        amount: int,
        raw_slot: str,
    ) -> CasinoResultDTO:
        config = await self._require_enabled_config(guild_id)
        if amount <= 0:
            raise InvalidAmountError("must_be_positive")
        if amount > MAX_BALANCE // 2:
            raise InvalidAmountError("exceeds_half_max")

        normalized = raw_slot.strip().lower()
        if normalized in RED_ALIASES:
            chosen = "red"
        elif normalized in BLACK_ALIASES:
            chosen = "black"
        else:
            raise InvalidAmountError("invalid_slot")

        won = chosen == self._rng.choice(["red", "black"])
        outcome = await self._repo.apply_casino_bet(
            guild_id,
            user_id,
            amount,
            won=won,
            start_balance=config.start_balance,
        )
        if outcome.status == "insufficient_funds":
            raise InsufficientFundsError(amount, config.currency_symbol)
        if outcome.status == "limit_exceeded":
            raise BalanceLimitExceededError(config.currency_symbol)

        await self._cache.invalidate_balance(guild_id, user_id)
        return CasinoResultDTO(
            won=won,
            amount=amount,
            payout=amount * 2 if won else 0,
            new_balance=outcome.balance,
            is_infinite=outcome.is_infinite,
            currency_symbol=config.currency_symbol,
        )

    async def _claim_timed_reward(
        self,
        guild_id: int,
        user_id: int,
        *,
        action: str,
        cooldown_seconds: int,
        min_reward: int,
        max_reward: int,
    ) -> RewardResultDTO:
        config = await self._require_enabled_config(guild_id)
        acquired, remaining = await self._cache.acquire_cooldown(
            action,
            guild_id,
            user_id,
            cooldown_seconds,
        )
        if not acquired:
            raise CooldownActiveError(remaining)

        reward = self._rng.randint(min_reward, max_reward)
        try:
            outcome = await self._repo.atomic_credit(
                guild_id,
                user_id,
                reward,
                start_balance=config.start_balance,
            )
        except Exception:
            await self._cache.release_cooldown(action, guild_id, user_id)
            raise

        if not outcome.applied:
            await self._cache.release_cooldown(action, guild_id, user_id)
            if outcome.is_infinite:
                raise InfiniteBalanceNotAllowedError()
            raise BalanceLimitExceededError(config.currency_symbol)

        await self._cache.invalidate_balance(guild_id, user_id)
        return RewardResultDTO(
            reward=reward,
            new_balance=outcome.balance,
            currency_symbol=config.currency_symbol,
        )

    async def work(self, guild_id: int, user_id: int) -> RewardResultDTO:
        return await self._claim_timed_reward(
            guild_id,
            user_id,
            action="work",
            cooldown_seconds=WORK_COOLDOWN_SECONDS,
            min_reward=100,
            max_reward=1000,
        )

    async def claim_daily(self, guild_id: int, user_id: int) -> RewardResultDTO:
        return await self._claim_timed_reward(
            guild_id,
            user_id,
            action="daily",
            cooldown_seconds=DAILY_COOLDOWN_SECONDS,
            min_reward=1000,
            max_reward=10000,
        )

    async def marry(self, guild_id: int, proposer_id: int, target_id: int) -> str:
        config = await self._require_enabled_config(guild_id)
        if proposer_id == target_id:
            raise SelfActionError()

        outcome = await self._repo.create_marriage(
            guild_id,
            proposer_id,
            target_id,
            fee=MARRIAGE_FEE,
            start_balance=config.start_balance,
        )
        if outcome.status == "already_married":
            raise AlreadyMarriedError()
        if outcome.status == "insufficient_funds":
            raise InsufficientFundsError(MARRIAGE_FEE, config.currency_symbol)

        await self._cache.invalidate_balance(guild_id, proposer_id, target_id)
        return config.currency_symbol

    async def divorce(self, guild_id: int, user_id: int) -> DivorceResultDTO:
        await self._require_enabled_config(guild_id)
        former_spouse_id = await self._repo.delete_marriage_by_user(guild_id, user_id)
        if former_spouse_id is None:
            raise NotMarriedError()
        await self._cache.invalidate_balance(guild_id, user_id, former_spouse_id)
        return DivorceResultDTO(user_id=user_id, former_spouse_id=former_spouse_id)

    async def _get_shop_items_cached(self, guild_id: int) -> list[ShopItemDTO]:
        cached = await self._cache.get_shop(guild_id)
        if cached is not None:
            return [_to_shop_dto(item) for item in cached]
        records = await self._repo.list_shop_items(guild_id)
        await self._cache.set_shop(guild_id, records)
        return [_to_shop_dto(item) for item in records]

    async def list_shop(self, guild_id: int) -> tuple[list[ShopItemDTO], str]:
        config = await self._require_enabled_config(guild_id)
        items = await self._get_shop_items_cached(guild_id)
        return items, config.currency_symbol

    async def add_shop_item(
        self,
        guild_id: int,
        role_id: int,
        role_name: str,
        price: int,
        *,
        has_manage_guild: bool,
        actor_role_ids: set[int],
    ) -> tuple[ShopItemDTO, str]:
        config = await self.check_admin_access(
            guild_id,
            has_manage_guild=has_manage_guild,
            actor_role_ids=actor_role_ids,
        )
        if price <= 0:
            raise InvalidAmountError("must_be_positive")
        if price > MAX_BALANCE:
            raise InvalidAmountError("exceeds_max")
        record = await self._repo.upsert_shop_item(guild_id, role_id, role_name, price)
        await self._cache.invalidate_shop(guild_id)
        return _to_shop_dto(record), config.currency_symbol

    async def edit_shop_item(
        self,
        guild_id: int,
        role_id: int,
        role_name: str,
        price: int,
        *,
        has_manage_guild: bool,
        actor_role_ids: set[int],
    ) -> tuple[ShopItemDTO, str]:
        config = await self.check_admin_access(
            guild_id,
            has_manage_guild=has_manage_guild,
            actor_role_ids=actor_role_ids,
        )
        if price <= 0:
            raise InvalidAmountError("must_be_positive")
        if price > MAX_BALANCE:
            raise InvalidAmountError("exceeds_max")
        record = await self._repo.update_shop_item_price(guild_id, role_id, role_name, price)
        if record is None:
            raise ShopItemNotFoundError(role_name)
        await self._cache.invalidate_shop(guild_id)
        return _to_shop_dto(record), config.currency_symbol

    async def remove_shop_item(
        self,
        guild_id: int,
        role_id: int,
        role_name: str,
        *,
        has_manage_guild: bool,
        actor_role_ids: set[int],
    ) -> None:
        await self.check_admin_access(
            guild_id,
            has_manage_guild=has_manage_guild,
            actor_role_ids=actor_role_ids,
        )
        deleted = await self._repo.delete_shop_item(guild_id, role_id)
        if not deleted:
            raise ShopItemNotFoundError(role_name)
        await self._cache.invalidate_shop(guild_id)

    async def get_shop_item(self, guild_id: int, role_id: int, role_name: str) -> ShopItemDTO:
        await self._require_enabled_config(guild_id)
        items = await self._get_shop_items_cached(guild_id)
        for item in items:
            if item.role_id == role_id:
                return item
        raise ShopItemNotFoundError(role_name)

    async def purchase_role(
        self,
        guild_id: int,
        user_id: int,
        role_id: int,
        role_name: str,
    ) -> PurchaseResultDTO:
        config = await self._require_enabled_config(guild_id)
        item = await self.get_shop_item(guild_id, role_id, role_name)
        outcome = await self._repo.debit_if_sufficient(
            guild_id,
            user_id,
            item.price,
            start_balance=config.start_balance,
        )
        if not outcome.success:
            raise InsufficientFundsError(item.price, config.currency_symbol)
        await self._cache.invalidate_balance(guild_id, user_id)
        return PurchaseResultDTO(
            item=item,
            charged=outcome.charged,
            currency_symbol=config.currency_symbol,
        )

    async def sell_role(
        self,
        guild_id: int,
        user_id: int,
        role_id: int,
        role_name: str,
    ) -> SaleResultDTO:
        config = await self._require_enabled_config(guild_id)
        item = await self.get_shop_item(guild_id, role_id, role_name)
        outcome = await self._repo.atomic_credit(
            guild_id,
            user_id,
            item.price,
            start_balance=config.start_balance,
        )
        if outcome.applied:
            await self._cache.invalidate_balance(guild_id, user_id)
            return SaleResultDTO(
                item=item,
                credited=item.price,
                capped=False,
                currency_symbol=config.currency_symbol,
            )
        return SaleResultDTO(
            item=item,
            credited=0,
            capped=True,
            currency_symbol=config.currency_symbol,
        )

    async def open_case(self, guild_id: int, user_id: int) -> CaseResultDTO:
        config = await self._require_enabled_config(guild_id)
        items = await self._get_shop_items_cached(guild_id)
        if len(items) <= 1:
            raise InsufficientShopItemsError()

        outcome = await self._repo.debit_if_sufficient(
            guild_id,
            user_id,
            CASE_PRICE,
            start_balance=config.start_balance,
        )
        if not outcome.success:
            raise InsufficientFundsError(CASE_PRICE, config.currency_symbol)

        await self._cache.invalidate_balance(guild_id, user_id)

        won_item: ShopItemDTO | None = None
        if self._rng.randint(1, 30) in range(20, 31):
            won_item = items[0]  # highest price (sorted price DESC, role_id ASC)
        elif self._rng.randint(1, 70) in range(21, 71):
            won_item = self._rng.choice(items[1:])

        return CaseResultDTO(
            cost=CASE_PRICE,
            charged=outcome.charged,
            won_item=won_item,
            currency_symbol=config.currency_symbol,
        )

    async def refund_balance(self, guild_id: int, user_id: int, amount: int) -> None:
        if amount <= 0:
            return
        config = await self.get_guild_config(guild_id)
        await self._repo.atomic_credit(
            guild_id,
            user_id,
            amount,
            start_balance=config.start_balance,
        )
        await self._cache.invalidate_balance(guild_id, user_id)
