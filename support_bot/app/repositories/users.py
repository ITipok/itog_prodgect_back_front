from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import get_password_hash, verify_password
from app.models.users import User


async def get_user_by_username(session: AsyncSession, username: str) -> User | None:
    return await session.scalar(select(User).where(User.username == username))


async def create_user(session: AsyncSession, username: str, password: str, is_superuser: bool = False) -> User:
    user = User(username=username, hashed_password=get_password_hash(password), is_superuser=is_superuser)
    session.add(user)
    await session.commit()
    return user


async def authenticate(session: AsyncSession, username: str, password: str) -> User | None:
    user = await get_user_by_username(session, username)
    if user and verify_password(password, user.hashed_password):
        return user
    return None
