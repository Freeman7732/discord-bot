from __future__ import annotations

from redis.asyncio import Redis


def create_redis_client(redis_url: str) -> Redis:
    """Create an async Redis client decoding text values as UTF-8."""
    return Redis.from_url(
        redis_url,
        encoding="utf-8",
        decode_responses=True,
    )
