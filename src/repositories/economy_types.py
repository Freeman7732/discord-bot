from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class GuildConfigRecord:
    guild_id: int
    enabled: bool
    currency_symbol: str
    start_balance: int
    bot_commander_role_id: int | None
    disabled_channel_ids: frozenset[int]


@dataclass(frozen=True, slots=True)
class AccountRecord:
    guild_id: int
    user_id: int
    balance: int
    is_infinite: bool


@dataclass(frozen=True, slots=True)
class ProfileRecord:
    guild_id: int
    user_id: int
    balance: int
    is_infinite: bool
    spouse_user_id: int | None


@dataclass(frozen=True, slots=True)
class ShopItemRecord:
    guild_id: int
    role_id: int
    role_name: str
    price: int


@dataclass(frozen=True, slots=True)
class CreditOutcome:
    applied: bool
    balance: int
    is_infinite: bool


@dataclass(frozen=True, slots=True)
class DebitOutcome:
    success: bool
    charged: int
    balance: int
    is_infinite: bool


@dataclass(frozen=True, slots=True)
class TransferOutcome:
    status: str  # "ok" | "insufficient_funds" | "limit_exceeded" | "invalid_infinite"
    amount: int | None = None
    transferred_all: bool = False
    transferred_infinite: bool = False


@dataclass(frozen=True, slots=True)
class CasinoOutcome:
    status: str  # "ok" | "insufficient_funds" | "limit_exceeded"
    balance: int = 0
    is_infinite: bool = False


@dataclass(frozen=True, slots=True)
class MarriageOutcome:
    status: str  # "ok" | "already_married" | "insufficient_funds"
