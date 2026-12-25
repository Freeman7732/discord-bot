from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class GuildEconomyConfigDTO:
    guild_id: int
    enabled: bool
    currency_symbol: str
    start_balance: int
    bot_commander_role_id: int | None
    disabled_channel_ids: frozenset[int]


@dataclass(frozen=True, slots=True)
class BalanceDTO:
    guild_id: int
    user_id: int
    balance: int
    is_infinite: bool
    rank: int
    currency_symbol: str

    @property
    def display_balance(self) -> str:
        return "inf" if self.is_infinite else str(self.balance)


@dataclass(frozen=True, slots=True)
class ProfileDTO:
    guild_id: int
    user_id: int
    balance: int
    is_infinite: bool
    spouse_user_id: int | None
    currency_symbol: str

    @property
    def display_balance(self) -> str:
        return "inf" if self.is_infinite else str(self.balance)


@dataclass(frozen=True, slots=True)
class ShopItemDTO:
    guild_id: int
    role_id: int
    role_name: str
    price: int


@dataclass(frozen=True, slots=True)
class TransferResultDTO:
    sender_id: int
    recipient_id: int
    amount: int | None
    transferred_all: bool
    transferred_infinite: bool
    currency_symbol: str


@dataclass(frozen=True, slots=True)
class CasinoResultDTO:
    won: bool
    amount: int
    payout: int
    new_balance: int
    is_infinite: bool
    currency_symbol: str


@dataclass(frozen=True, slots=True)
class RewardResultDTO:
    reward: int
    new_balance: int
    currency_symbol: str


@dataclass(frozen=True, slots=True)
class CaseResultDTO:
    cost: int
    charged: int
    won_item: ShopItemDTO | None
    currency_symbol: str


@dataclass(frozen=True, slots=True)
class PurchaseResultDTO:
    item: ShopItemDTO
    charged: int
    currency_symbol: str


@dataclass(frozen=True, slots=True)
class SaleResultDTO:
    item: ShopItemDTO
    credited: int
    capped: bool
    currency_symbol: str


@dataclass(frozen=True, slots=True)
class DivorceResultDTO:
    user_id: int
    former_spouse_id: int


class EconomyError(Exception):
    """Base error for the economy domain."""


class EconomyDisabledError(EconomyError):
    """Raised when the economy module is disabled for the guild."""


class CooldownActiveError(EconomyError):
    def __init__(self, retry_after_seconds: int) -> None:
        self.retry_after_seconds = retry_after_seconds
        super().__init__(f"Cooldown active ({retry_after_seconds}s remaining)")


class InsufficientFundsError(EconomyError):
    def __init__(self, required: int, currency_symbol: str) -> None:
        self.required = required
        self.currency_symbol = currency_symbol
        super().__init__(f"Insufficient funds (required {required} {currency_symbol})")


class BalanceLimitExceededError(EconomyError):
    def __init__(self, currency_symbol: str) -> None:
        self.currency_symbol = currency_symbol
        super().__init__("Balance limit exceeded")


class InvalidAmountError(EconomyError):
    def __init__(self, reason: str) -> None:
        self.reason = reason
        super().__init__(reason)


class InfiniteBalanceNotAllowedError(EconomyError):
    """Raised when an operation cannot be used by an infinite-balance user."""


class SelfActionError(EconomyError):
    """Raised when a user targets themselves in pay or marry."""


class AlreadyMarriedError(EconomyError):
    """Raised when either user is already married."""


class NotMarriedError(EconomyError):
    """Raised when attempting to divorce while unmarried."""


class ShopItemNotFoundError(EconomyError):
    def __init__(self, role_name: str) -> None:
        self.role_name = role_name
        super().__init__(f"Role '{role_name}' is not in the shop")


class InsufficientShopItemsError(EconomyError):
    """Raised when opening a case with fewer than 2 items in the shop."""


class PermissionDeniedError(EconomyError):
    def __init__(self, required_role_id: int | None) -> None:
        self.required_role_id = required_role_id
        super().__init__("Insufficient permissions for economy administration")
