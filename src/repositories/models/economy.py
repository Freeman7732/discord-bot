from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    Text,
    UniqueConstraint,
    asc,
    desc,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from src.repositories.models.base import Base

MAX_BALANCE = 10**18


class EconomyGuildConfig(Base):
    __tablename__ = "economy_guild_configs"
    __table_args__ = (
        CheckConstraint(
            "char_length(currency_symbol) BETWEEN 1 AND 64",
            name="currency_symbol_len",
        ),
        CheckConstraint(
            f"start_balance >= 0 AND start_balance <= {MAX_BALANCE}",
            name="start_balance_range",
        ),
    )

    guild_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=False)
    enabled: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("false"))
    currency_symbol: Mapped[str] = mapped_column(Text, nullable=False, server_default=text("'💎'"))
    start_balance: Mapped[int] = mapped_column(BigInteger, nullable=False, server_default=text("0"))
    bot_commander_role_id: Mapped[int | None] = mapped_column(BigInteger, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )


class EconomyDisabledChannel(Base):
    __tablename__ = "economy_disabled_channels"

    guild_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("economy_guild_configs.guild_id", ondelete="CASCADE"),
        primary_key=True,
        autoincrement=False,
    )
    channel_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


class EconomyMarriage(Base):
    __tablename__ = "economy_marriages"
    __table_args__ = (
        CheckConstraint("user_a_id < user_b_id", name="user_order"),
        UniqueConstraint("guild_id", "user_a_id", "user_b_id", name="uq_economy_marriages_pair"),
        Index("idx_economy_marriages_guild_user_a", "guild_id", "user_a_id"),
        Index("idx_economy_marriages_guild_user_b", "guild_id", "user_b_id"),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    guild_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("economy_guild_configs.guild_id", ondelete="CASCADE"),
        nullable=False,
    )
    user_a_id: Mapped[int] = mapped_column(BigInteger, nullable=False)
    user_b_id: Mapped[int] = mapped_column(BigInteger, nullable=False)
    married_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


class EconomyAccount(Base):
    __tablename__ = "economy_accounts"
    __table_args__ = (
        CheckConstraint(
            f"balance >= 0 AND balance <= {MAX_BALANCE}",
            name="balance_range",
        ),
        Index(
            "idx_economy_accounts_leaderboard",
            "guild_id",
            desc("is_infinite"),
            desc("balance"),
            asc("user_id"),
        ),
        Index(
            "idx_economy_accounts_marriage_id",
            "marriage_id",
            postgresql_where=text("marriage_id IS NOT NULL"),
        ),
    )

    guild_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("economy_guild_configs.guild_id", ondelete="CASCADE"),
        primary_key=True,
        autoincrement=False,
    )
    user_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=False)
    balance: Mapped[int] = mapped_column(BigInteger, nullable=False, server_default=text("0"))
    is_infinite: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("false"))
    marriage_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey("economy_marriages.id", ondelete="SET NULL"),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )


class EconomyShopItem(Base):
    __tablename__ = "economy_shop_items"
    __table_args__ = (
        CheckConstraint("char_length(role_name) >= 1", name="role_name_nonempty"),
        CheckConstraint(f"price > 0 AND price <= {MAX_BALANCE}", name="price_range"),
        Index("idx_economy_shop_items_guild_price", "guild_id", desc("price"), asc("role_id")),
    )

    guild_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("economy_guild_configs.guild_id", ondelete="CASCADE"),
        primary_key=True,
        autoincrement=False,
    )
    role_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=False)
    role_name: Mapped[str] = mapped_column(Text, nullable=False)
    price: Mapped[int] = mapped_column(BigInteger, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )
