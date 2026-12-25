from __future__ import annotations

import os
from dataclasses import dataclass

from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from src.repositories.database import create_engine, create_session_factory
from src.repositories.economy_cache import EconomyCache
from src.repositories.economy_repository import EconomyRepository
from src.repositories.redis_client import create_redis_client
from src.services.economy_service import EconomyService


@dataclass(slots=True)
class BotContainer:
    """Dependency container holding async infrastructure and domain services."""

    engine: AsyncEngine
    session_factory: async_sessionmaker[AsyncSession]
    redis: Redis
    economy_service: EconomyService

    @classmethod
    def from_urls(cls, *, database_url: str, redis_url: str) -> BotContainer:
        engine = create_engine(database_url)
        session_factory = create_session_factory(engine)
        redis = create_redis_client(redis_url)
        economy_repo = EconomyRepository(session_factory)
        economy_cache = EconomyCache(redis)
        economy_service = EconomyService(economy_repo, economy_cache)
        return cls(
            engine=engine,
            session_factory=session_factory,
            redis=redis,
            economy_service=economy_service,
        )

    @classmethod
    def from_env(cls) -> BotContainer:
        database_url = os.getenv("DATABASE_URL", "").strip()
        redis_url = os.getenv("REDIS_URL", "").strip()
        if not database_url:
            raise RuntimeError("DATABASE_URL environment variable is not set")
        if not redis_url:
            raise RuntimeError("REDIS_URL environment variable is not set")
        return cls.from_urls(database_url=database_url, redis_url=redis_url)

    async def close(self) -> None:
        await self.redis.aclose()
        await self.engine.dispose()
