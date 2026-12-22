from alembic import context
from sqlalchemy import create_engine

from app.core.database import DATABASE_SYNC
from app.models import Base

with create_engine(DATABASE_SYNC).connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
