from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import select, insert, update, delete
from src.core.config import get_settings

class Base(DeclarativeBase):
    pass


def _make_engine():
    settings = get_settings()
    return create_async_engine(
        settings.database_url,
        echo=settings.debug,
        pool_pre_ping=True,
    )


engine = _make_engine()

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


async def execute_query(query):
    async with get_db() as session:
        return await session.execute(query)


async def fetch_all(query):
    return (await execute_query(query)).all()


async def fetch_one(query):
    return (await execute_query(query)).one()


async def insert_data(table, data):
    query = insert(table).values(data)
    await execute_query(query)


async def update_data(table, data, condition):
    query = update(table).values(data).where(condition)
    await execute_query(query)


async def delete_data(table, condition):
    query = delete(table).where(condition)
    await execute_query(query)