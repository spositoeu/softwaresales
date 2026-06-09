from sqlalchemy import create_engine, Column, Integer, UUID, VARCHAR, TEXT
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import sessionmaker
from .models import DeclarativeBase

DATABASE_URL = "postgresql://user:password@host:port/database_name"

engine = create_engine(DATABASE_URL, pool_size=5, max_overflow=20)

async def create_async_session():
    """Creates an async SQLAlchemy session."""
    session_class = sessionmaker(autocommit=False, autoflush=False, bind=engine, class_=DeclarativeBase)
    async with session_class() as session:
        yield session

Base.metadata.create_all(bind=engine)