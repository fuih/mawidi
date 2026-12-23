"""
Async SQLAlchemy engine and session factory.
"""

from typing import Any
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings

engine_kwargs: dict[str, Any] = {"echo": False, "pool_pre_ping": True}
if not settings.DATABASE_URL.startswith("sqlite"):
    engine_kwargs["pool_size"] = settings.DB_POOL_SIZE
    engine_kwargs["max_overflow"] = settings.DB_MAX_OVERFLOW
    
    # Note: For Neon serverless Postgres, consider lowering pool_size or using PgBouncer.

# Create the async engine
engine = create_async_engine(settings.DATABASE_URL, **engine_kwargs)

# Session factory – expire_on_commit=False so we can access attributes after commit.
async_session_factory = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI dependency that yields an async DB session and ensures cleanup."""
    async with async_session_factory() as session:
        try:
            yield session
        finally:
            await session.close()
