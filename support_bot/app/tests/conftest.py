import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from app.api.deps import get_session
from app.main import app
from app.models import Base


@pytest_asyncio.fixture
async def client():
    # новая база в памяти для каждого теста
    engine = create_async_engine("sqlite+aiosqlite://", poolclass=StaticPool)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    maker = async_sessionmaker(engine, expire_on_commit=False)

    async def test_session():
        async with maker() as session:
            yield session

    app.dependency_overrides[get_session] = test_session  # подменяем БД
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()
    await engine.dispose()


@pytest.fixture
def auth(client: AsyncClient):
    # возвращает функцию: регистрирует пользователя и отдаёт заголовок с токеном
    async def login(name: str) -> dict[str, str]:
        await client.post("/auth/register", json={"username": name, "password": "password123"})
        r = await client.post("/auth/login", data={"username": name, "password": "password123"})
        return {"Authorization": f"Bearer {r.json()['access_token']}"}

    return login


@pytest_asyncio.fixture
async def headers(auth):
    return await auth("student")
