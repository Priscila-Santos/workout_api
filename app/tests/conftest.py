import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.db.session import get_session
from app.main import app

# URL do SQLite em memória para testes
DATABASE_URL_TEST = "sqlite+aiosqlite:///:memory:"

@pytest.fixture(scope="session")
def engine():
    return create_async_engine(
        DATABASE_URL_TEST, echo=False, future=True
    )

@pytest.fixture(scope="session")
def async_session_factory(engine):
    return sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
        future=True,
    )

@pytest.fixture(scope="session", autouse=True)
async def prepare_database(engine):
    # Cria todas as tabelas antes de rodar os testes
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

@pytest.fixture
async def client(async_session_factory):
    # Override da dependência de sessão para usar nosso SQLite em memória
    async def _get_test_session():
        async with async_session_factory() as session:
            yield session

    app.dependency_overrides[get_session] = _get_test_session

    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac