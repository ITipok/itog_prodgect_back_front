import asyncio

from app.core.database import AsyncSessionLocal
from app.repositories.users import create_user, get_user_by_username


async def create_superuser() -> None:
    async with AsyncSessionLocal() as session:
        if await get_user_by_username(session, "admin"):
            print("Пользователь admin уже существует")
            return
        await create_user(session, "admin", "admin123", is_superuser=True)
        print("Администратор создан: admin / admin123")


if __name__ == "__main__":
    asyncio.run(create_superuser())
