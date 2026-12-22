from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

DATABASE_ASYNC = "sqlite+aiosqlite:///./chat.db"  # для приложения
DATABASE_SYNC = "sqlite:///./chat.db"             # для Alembic

engine = create_async_engine(DATABASE_ASYNC)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)
