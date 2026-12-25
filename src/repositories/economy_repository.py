from __future__ import annotations

from sqlalchemy import and_, delete, func, or_, select, update
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from src.repositories.economy_types import (
    AccountRecord,
    CasinoOutcome,
    CreditOutcome,
    DebitOutcome,
    GuildConfigRecord,
    MarriageOutcome,
    ProfileRecord,
    ShopItemRecord,
    TransferOutcome,
)
from src.repositories.models.economy import (
    MAX_BALANCE,
    EconomyAccount,
    EconomyDisabledChannel,
    EconomyGuildConfig,
    EconomyMarriage,
    EconomyShopItem,
)

_UNSET = object()


class EconomyRepository:
    """Async PostgreSQL repository for the economy domain."""

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory

    async def _ensure_guild_config(self, session: AsyncSession, guild_id: int) -> None:
        stmt = (
            pg_insert(EconomyGuildConfig)
            .values(guild_id=guild_id)
            .on_conflict_do_nothing(index_elements=[EconomyGuildConfig.guild_id])
        )
        await session.execute(stmt)

    async def _ensure_account(
        self,
        session: AsyncSession,
        guild_id: int,
        user_id: int,
        start_balance: int,
    ) -> None:
        stmt = (
            pg_insert(EconomyAccount)
            .values(
                guild_id=guild_id,
                user_id=user_id,
                balance=start_balance,
                is_infinite=False,
            )
            .on_conflict_do_nothing(
                index_elements=[EconomyAccount.guild_id, EconomyAccount.user_id]
            )
        )
        await session.execute(stmt)

    async def get_guild_config(self, guild_id: int) -> GuildConfigRecord | None:
        async with self._session_factory() as session:
            cfg = await session.get(EconomyGuildConfig, guild_id)
            if cfg is None:
                return None
            channel_rows = await session.scalars(
                select(EconomyDisabledChannel.channel_id).where(
                    EconomyDisabledChannel.guild_id == guild_id
                )
            )
            return GuildConfigRecord(
                guild_id=cfg.guild_id,
                enabled=cfg.enabled,
                currency_symbol=cfg.currency_symbol,
                start_balance=cfg.start_balance,
                bot_commander_role_id=cfg.bot_commander_role_id,
                disabled_channel_ids=frozenset(channel_rows.all()),
            )

    async def upsert_guild_config(
        self,
        guild_id: int,
        *,
        enabled: bool | None = None,
        currency_symbol: str | None = None,
        start_balance: int | None = None,
        bot_commander_role_id: int | None | object = _UNSET,
    ) -> GuildConfigRecord:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_guild_config(session, guild_id)
                updates: dict[str, object] = {}
                if enabled is not None:
                    updates["enabled"] = enabled
                if currency_symbol is not None:
                    updates["currency_symbol"] = currency_symbol
                if start_balance is not None:
                    updates["start_balance"] = start_balance
                if bot_commander_role_id is not _UNSET:
                    updates["bot_commander_role_id"] = bot_commander_role_id
                if updates:
                    updates["updated_at"] = func.now()
                    await session.execute(
                        update(EconomyGuildConfig)
                        .where(EconomyGuildConfig.guild_id == guild_id)
                        .values(**updates)
                    )
                cfg = await session.get(EconomyGuildConfig, guild_id)
                assert cfg is not None
                channel_rows = await session.scalars(
                    select(EconomyDisabledChannel.channel_id).where(
                        EconomyDisabledChannel.guild_id == guild_id
                    )
                )
                return GuildConfigRecord(
                    guild_id=cfg.guild_id,
                    enabled=cfg.enabled,
                    currency_symbol=cfg.currency_symbol,
                    start_balance=cfg.start_balance,
                    bot_commander_role_id=cfg.bot_commander_role_id,
                    disabled_channel_ids=frozenset(channel_rows.all()),
                )

    async def add_disabled_channel(self, guild_id: int, channel_id: int) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_guild_config(session, guild_id)
                stmt = (
                    pg_insert(EconomyDisabledChannel)
                    .values(guild_id=guild_id, channel_id=channel_id)
                    .on_conflict_do_nothing(
                        index_elements=[
                            EconomyDisabledChannel.guild_id,
                            EconomyDisabledChannel.channel_id,
                        ]
                    )
                )
                await session.execute(stmt)

    async def remove_disabled_channel(self, guild_id: int, channel_id: int) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                await session.execute(
                    delete(EconomyDisabledChannel).where(
                        EconomyDisabledChannel.guild_id == guild_id,
                        EconomyDisabledChannel.channel_id == channel_id,
                    )
                )

    async def get_or_create_account(
        self,
        guild_id: int,
        user_id: int,
        start_balance: int,
    ) -> AccountRecord:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_account(session, guild_id, user_id, start_balance)
                row = await session.execute(
                    select(EconomyAccount.balance, EconomyAccount.is_infinite).where(
                        EconomyAccount.guild_id == guild_id,
                        EconomyAccount.user_id == user_id,
                    )
                )
                balance, is_infinite = row.one()
                return AccountRecord(
                    guild_id=guild_id,
                    user_id=user_id,
                    balance=balance,
                    is_infinite=is_infinite,
                )

    async def get_account_rank(
        self,
        guild_id: int,
        balance: int,
        is_infinite: bool,
    ) -> int:
        async with self._session_factory() as session:
            if is_infinite:
                return 1
            stmt = select(func.count()).select_from(EconomyAccount).where(
                EconomyAccount.guild_id == guild_id,
                or_(
                    EconomyAccount.is_infinite.is_(True),
                    and_(
                        EconomyAccount.is_infinite.is_(False),
                        EconomyAccount.balance > balance,
                    ),
                ),
            )
            ahead = await session.scalar(stmt)
            return int(ahead or 0) + 1

    async def get_profile(
        self,
        guild_id: int,
        user_id: int,
        start_balance: int,
    ) -> ProfileRecord:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_account(session, guild_id, user_id, start_balance)
                stmt = (
                    select(
                        EconomyAccount.balance,
                        EconomyAccount.is_infinite,
                        EconomyMarriage.user_a_id,
                        EconomyMarriage.user_b_id,
                    )
                    .outerjoin(
                        EconomyMarriage,
                        EconomyAccount.marriage_id == EconomyMarriage.id,
                    )
                    .where(
                        EconomyAccount.guild_id == guild_id,
                        EconomyAccount.user_id == user_id,
                    )
                )
                balance, is_infinite, user_a_id, user_b_id = (await session.execute(stmt)).one()
                spouse_id: int | None = None
                if user_a_id is not None and user_b_id is not None:
                    spouse_id = user_b_id if user_a_id == user_id else user_a_id
                return ProfileRecord(
                    guild_id=guild_id,
                    user_id=user_id,
                    balance=balance,
                    is_infinite=is_infinite,
                    spouse_user_id=spouse_id,
                )

    async def atomic_credit(
        self,
        guild_id: int,
        user_id: int,
        amount: int,
        start_balance: int,
        max_balance: int = MAX_BALANCE,
    ) -> CreditOutcome:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_account(session, guild_id, user_id, start_balance)
                stmt = (
                    update(EconomyAccount)
                    .where(
                        EconomyAccount.guild_id == guild_id,
                        EconomyAccount.user_id == user_id,
                        EconomyAccount.is_infinite.is_(False),
                        EconomyAccount.balance + amount <= max_balance,
                    )
                    .values(
                        balance=EconomyAccount.balance + amount,
                        updated_at=func.now(),
                    )
                    .returning(EconomyAccount.balance)
                )
                updated_balance = (await session.execute(stmt)).scalar_one_or_none()
                if updated_balance is not None:
                    return CreditOutcome(
                        applied=True,
                        balance=int(updated_balance),
                        is_infinite=False,
                    )
                row = (
                    await session.execute(
                        select(EconomyAccount.balance, EconomyAccount.is_infinite).where(
                            EconomyAccount.guild_id == guild_id,
                            EconomyAccount.user_id == user_id,
                        )
                    )
                ).one()
                return CreditOutcome(
                    applied=False,
                    balance=int(row[0]),
                    is_infinite=bool(row[1]),
                )

    async def set_infinite_balance(
        self,
        guild_id: int,
        user_id: int,
        start_balance: int,
    ) -> None:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_account(session, guild_id, user_id, start_balance)
                await session.execute(
                    update(EconomyAccount)
                    .where(
                        EconomyAccount.guild_id == guild_id,
                        EconomyAccount.user_id == user_id,
                    )
                    .values(balance=0, is_infinite=True, updated_at=func.now())
                )

    async def transfer_balance(
        self,
        guild_id: int,
        sender_id: int,
        recipient_id: int,
        *,
        amount: int | None,
        transfer_all: bool,
        transfer_inf: bool,
        start_balance: int,
        max_balance: int = MAX_BALANCE,
    ) -> TransferOutcome:
        async with self._session_factory() as session:
            async with session.begin():
                first_uid, second_uid = sorted((sender_id, recipient_id))
                await self._ensure_account(session, guild_id, first_uid, start_balance)
                await self._ensure_account(session, guild_id, second_uid, start_balance)

                rows = (
                    await session.scalars(
                        select(EconomyAccount)
                        .where(
                            EconomyAccount.guild_id == guild_id,
                            EconomyAccount.user_id.in_([first_uid, second_uid]),
                        )
                        .order_by(EconomyAccount.user_id.asc())
                        .with_for_update()
                    )
                ).all()
                accounts = {acc.user_id: acc for acc in rows}
                sender = accounts[sender_id]
                recipient = accounts[recipient_id]

                if sender.is_infinite:
                    if transfer_all or transfer_inf:
                        sender.is_infinite = False
                        sender.balance = 0
                        recipient.is_infinite = True
                        recipient.balance = 0
                        return TransferOutcome(
                            status="ok",
                            amount=None,
                            transferred_all=True,
                            transferred_infinite=True,
                        )
                    assert amount is not None
                    if not recipient.is_infinite:
                        if recipient.balance + amount > max_balance:
                            return TransferOutcome(status="limit_exceeded")
                        recipient.balance += amount
                    return TransferOutcome(
                        status="ok",
                        amount=amount,
                        transferred_all=False,
                        transferred_infinite=False,
                    )

                if transfer_inf:
                    return TransferOutcome(status="invalid_infinite")

                if transfer_all:
                    if sender.balance <= 0:
                        return TransferOutcome(status="insufficient_funds")
                    actual = sender.balance
                else:
                    assert amount is not None
                    if sender.balance < amount:
                        return TransferOutcome(status="insufficient_funds")
                    actual = amount

                if not recipient.is_infinite and recipient.balance + actual > max_balance:
                    return TransferOutcome(status="limit_exceeded")

                sender.balance -= actual
                if not recipient.is_infinite:
                    recipient.balance += actual
                return TransferOutcome(
                    status="ok",
                    amount=actual,
                    transferred_all=transfer_all,
                    transferred_infinite=False,
                )

    async def apply_casino_bet(
        self,
        guild_id: int,
        user_id: int,
        amount: int,
        *,
        won: bool,
        start_balance: int,
        max_balance: int = MAX_BALANCE,
    ) -> CasinoOutcome:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_account(session, guild_id, user_id, start_balance)
                account = (
                    await session.scalars(
                        select(EconomyAccount)
                        .where(
                            EconomyAccount.guild_id == guild_id,
                            EconomyAccount.user_id == user_id,
                        )
                        .with_for_update()
                    )
                ).one()

                if account.is_infinite:
                    return CasinoOutcome(status="ok", balance=0, is_infinite=True)

                if account.balance < amount:
                    return CasinoOutcome(
                        status="insufficient_funds",
                        balance=account.balance,
                        is_infinite=False,
                    )

                if won:
                    if account.balance + amount > max_balance:
                        return CasinoOutcome(
                            status="limit_exceeded",
                            balance=account.balance,
                            is_infinite=False,
                        )
                    account.balance += amount
                else:
                    account.balance -= amount

                return CasinoOutcome(
                    status="ok",
                    balance=account.balance,
                    is_infinite=False,
                )

    async def create_marriage(
        self,
        guild_id: int,
        proposer_id: int,
        target_id: int,
        *,
        fee: int,
        start_balance: int,
    ) -> MarriageOutcome:
        async with self._session_factory() as session:
            async with session.begin():
                user_a_id, user_b_id = sorted((proposer_id, target_id))
                await self._ensure_account(session, guild_id, user_a_id, start_balance)
                await self._ensure_account(session, guild_id, user_b_id, start_balance)

                rows = (
                    await session.scalars(
                        select(EconomyAccount)
                        .where(
                            EconomyAccount.guild_id == guild_id,
                            EconomyAccount.user_id.in_([user_a_id, user_b_id]),
                        )
                        .order_by(EconomyAccount.user_id.asc())
                        .with_for_update()
                    )
                ).all()
                accounts = {acc.user_id: acc for acc in rows}
                acc_a = accounts[user_a_id]
                acc_b = accounts[user_b_id]

                if acc_a.marriage_id is not None or acc_b.marriage_id is not None:
                    return MarriageOutcome(status="already_married")

                if (not acc_a.is_infinite and acc_a.balance < fee) or (
                    not acc_b.is_infinite and acc_b.balance < fee
                ):
                    return MarriageOutcome(status="insufficient_funds")

                if not acc_a.is_infinite:
                    acc_a.balance -= fee
                if not acc_b.is_infinite:
                    acc_b.balance -= fee

                marriage = EconomyMarriage(
                    guild_id=guild_id,
                    user_a_id=user_a_id,
                    user_b_id=user_b_id,
                )
                session.add(marriage)
                await session.flush()

                acc_a.marriage_id = marriage.id
                acc_b.marriage_id = marriage.id
                return MarriageOutcome(status="ok")

    async def delete_marriage_by_user(self, guild_id: int, user_id: int) -> int | None:
        async with self._session_factory() as session:
            async with session.begin():
                marriage_id = (
                    await session.execute(
                        select(EconomyAccount.marriage_id)
                        .where(
                            EconomyAccount.guild_id == guild_id,
                            EconomyAccount.user_id == user_id,
                        )
                        .with_for_update()
                    )
                ).scalar_one_or_none()
                if marriage_id is None:
                    return None

                deleted = (
                    await session.execute(
                        delete(EconomyMarriage)
                        .where(EconomyMarriage.id == marriage_id)
                        .returning(EconomyMarriage.user_a_id, EconomyMarriage.user_b_id)
                    )
                ).one_or_none()
                if deleted is None:
                    return None
                user_a_id, user_b_id = deleted
                return int(user_b_id if user_a_id == user_id else user_a_id)

    async def list_shop_items(self, guild_id: int) -> list[ShopItemRecord]:
        async with self._session_factory() as session:
            rows = (
                await session.scalars(
                    select(EconomyShopItem)
                    .where(EconomyShopItem.guild_id == guild_id)
                    .order_by(EconomyShopItem.price.desc(), EconomyShopItem.role_id.asc())
                )
            ).all()
            return [
                ShopItemRecord(
                    guild_id=item.guild_id,
                    role_id=item.role_id,
                    role_name=item.role_name,
                    price=item.price,
                )
                for item in rows
            ]

    async def get_shop_item(self, guild_id: int, role_id: int) -> ShopItemRecord | None:
        async with self._session_factory() as session:
            item = await session.get(EconomyShopItem, (guild_id, role_id))
            if item is None:
                return None
            return ShopItemRecord(
                guild_id=item.guild_id,
                role_id=item.role_id,
                role_name=item.role_name,
                price=item.price,
            )

    async def upsert_shop_item(
        self,
        guild_id: int,
        role_id: int,
        role_name: str,
        price: int,
    ) -> ShopItemRecord:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_guild_config(session, guild_id)
                stmt = (
                    pg_insert(EconomyShopItem)
                    .values(
                        guild_id=guild_id,
                        role_id=role_id,
                        role_name=role_name,
                        price=price,
                    )
                    .on_conflict_do_update(
                        index_elements=[EconomyShopItem.guild_id, EconomyShopItem.role_id],
                        set_={
                            "role_name": role_name,
                            "price": price,
                            "updated_at": func.now(),
                        },
                    )
                )
                await session.execute(stmt)
                return ShopItemRecord(
                    guild_id=guild_id,
                    role_id=role_id,
                    role_name=role_name,
                    price=price,
                )

    async def update_shop_item_price(
        self,
        guild_id: int,
        role_id: int,
        role_name: str,
        price: int,
    ) -> ShopItemRecord | None:
        async with self._session_factory() as session:
            async with session.begin():
                row = (
                    await session.execute(
                        update(EconomyShopItem)
                        .where(
                            EconomyShopItem.guild_id == guild_id,
                            EconomyShopItem.role_id == role_id,
                        )
                        .values(role_name=role_name, price=price, updated_at=func.now())
                        .returning(
                            EconomyShopItem.guild_id,
                            EconomyShopItem.role_id,
                            EconomyShopItem.role_name,
                            EconomyShopItem.price,
                        )
                    )
                ).one_or_none()
                if row is None:
                    return None
                return ShopItemRecord(
                    guild_id=int(row[0]),
                    role_id=int(row[1]),
                    role_name=str(row[2]),
                    price=int(row[3]),
                )

    async def delete_shop_item(self, guild_id: int, role_id: int) -> bool:
        async with self._session_factory() as session:
            async with session.begin():
                result = await session.execute(
                    delete(EconomyShopItem)
                    .where(
                        EconomyShopItem.guild_id == guild_id,
                        EconomyShopItem.role_id == role_id,
                    )
                    .returning(EconomyShopItem.role_id)
                )
                return result.scalar_one_or_none() is not None

    async def debit_if_sufficient(
        self,
        guild_id: int,
        user_id: int,
        amount: int,
        start_balance: int,
    ) -> DebitOutcome:
        async with self._session_factory() as session:
            async with session.begin():
                await self._ensure_account(session, guild_id, user_id, start_balance)
                account = (
                    await session.scalars(
                        select(EconomyAccount)
                        .where(
                            EconomyAccount.guild_id == guild_id,
                            EconomyAccount.user_id == user_id,
                        )
                        .with_for_update()
                    )
                ).one()
                if account.is_infinite:
                    return DebitOutcome(success=True, charged=0, balance=0, is_infinite=True)
                if account.balance < amount:
                    return DebitOutcome(
                        success=False,
                        charged=0,
                        balance=account.balance,
                        is_infinite=False,
                    )
                account.balance -= amount
                return DebitOutcome(
                    success=True,
                    charged=amount,
                    balance=account.balance,
                    is_infinite=False,
                )
