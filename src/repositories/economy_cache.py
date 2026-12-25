from __future__ import annotations

import json
from typing import Any

from redis.asyncio import Redis

from src.repositories.economy_types import GuildConfigRecord, ShopItemRecord

DEFAULT_GUILD_CONFIG_TTL = 300
DEFAULT_BALANCE_TTL = 60
DEFAULT_SHOP_TTL = 300


class EconomyCache:
    """Redis cache-aside and atomic cooldown store for the economy domain."""

    def __init__(self, redis: Redis) -> None:
        self._redis = redis

    @staticmethod
    def guild_config_key(guild_id: int) -> str:
        return f"bot:economy:guild_config:{guild_id}"

    @staticmethod
    def balance_key(guild_id: int, user_id: int) -> str:
        return f"bot:economy:balance:{guild_id}:{user_id}"

    @staticmethod
    def shop_key(guild_id: int) -> str:
        return f"bot:economy:shop:{guild_id}"

    @staticmethod
    def cooldown_key(action: str, guild_id: int, user_id: int) -> str:
        return f"bot:economy:cooldown:{action}:{guild_id}:{user_id}"

    async def get_guild_config(self, guild_id: int) -> GuildConfigRecord | None:
        raw = await self._redis.get(self.guild_config_key(guild_id))
        if raw is None:
            return None
        payload: dict[str, Any] = json.loads(raw)
        return GuildConfigRecord(
            guild_id=int(payload["guild_id"]),
            enabled=bool(payload["enabled"]),
            currency_symbol=str(payload["currency_symbol"]),
            start_balance=int(payload["start_balance"]),
            bot_commander_role_id=(
                int(payload["bot_commander_role_id"])
                if payload["bot_commander_role_id"] is not None
                else None
            ),
            disabled_channel_ids=frozenset(int(cid) for cid in payload["disabled_channel_ids"]),
        )

    async def set_guild_config(
        self,
        config: GuildConfigRecord,
        *,
        ttl: int = DEFAULT_GUILD_CONFIG_TTL,
    ) -> None:
        payload = {
            "guild_id": config.guild_id,
            "enabled": config.enabled,
            "currency_symbol": config.currency_symbol,
            "start_balance": config.start_balance,
            "bot_commander_role_id": config.bot_commander_role_id,
            "disabled_channel_ids": sorted(config.disabled_channel_ids),
        }
        await self._redis.set(
            self.guild_config_key(config.guild_id),
            json.dumps(payload, separators=(",", ":")),
            ex=ttl,
        )

    async def invalidate_guild_config(self, guild_id: int) -> None:
        await self._redis.delete(self.guild_config_key(guild_id))

    async def get_balance(self, guild_id: int, user_id: int) -> tuple[int, bool] | None:
        raw = await self._redis.get(self.balance_key(guild_id, user_id))
        if raw is None:
            return None
        payload: dict[str, Any] = json.loads(raw)
        return int(payload["balance"]), bool(payload["is_infinite"])

    async def set_balance(
        self,
        guild_id: int,
        user_id: int,
        balance: int,
        is_infinite: bool,
        *,
        ttl: int = DEFAULT_BALANCE_TTL,
    ) -> None:
        payload = {"balance": balance, "is_infinite": is_infinite}
        await self._redis.set(
            self.balance_key(guild_id, user_id),
            json.dumps(payload, separators=(",", ":")),
            ex=ttl,
        )

    async def invalidate_balance(self, guild_id: int, *user_ids: int) -> None:
        keys = [self.balance_key(guild_id, uid) for uid in set(user_ids)]
        if keys:
            await self._redis.delete(*keys)

    async def get_shop(self, guild_id: int) -> list[ShopItemRecord] | None:
        raw = await self._redis.get(self.shop_key(guild_id))
        if raw is None:
            return None
        items: list[dict[str, Any]] = json.loads(raw)
        return [
            ShopItemRecord(
                guild_id=guild_id,
                role_id=int(item["role_id"]),
                role_name=str(item["role_name"]),
                price=int(item["price"]),
            )
            for item in items
        ]

    async def set_shop(
        self,
        guild_id: int,
        items: list[ShopItemRecord],
        *,
        ttl: int = DEFAULT_SHOP_TTL,
    ) -> None:
        payload = [
            {
                "role_id": item.role_id,
                "role_name": item.role_name,
                "price": item.price,
            }
            for item in items
        ]
        await self._redis.set(
            self.shop_key(guild_id),
            json.dumps(payload, separators=(",", ":")),
            ex=ttl,
        )

    async def invalidate_shop(self, guild_id: int) -> None:
        await self._redis.delete(self.shop_key(guild_id))

    async def acquire_cooldown(
        self,
        action: str,
        guild_id: int,
        user_id: int,
        ttl_seconds: int,
    ) -> tuple[bool, int]:
        key = self.cooldown_key(action, guild_id, user_id)
        acquired = bool(await self._redis.set(key, "1", ex=ttl_seconds, nx=True))
        if acquired:
            return True, 0
        remaining = await self._redis.ttl(key)
        return False, max(int(remaining), 1)

    async def release_cooldown(self, action: str, guild_id: int, user_id: int) -> None:
        await self._redis.delete(self.cooldown_key(action, guild_id, user_id))
