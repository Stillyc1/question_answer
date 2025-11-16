import asyncio
import sys
from typing import AsyncGenerator

import pytest
from fastapi import FastAPI
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.api.questions import router
from app.core.models import Base


# Создаём тестовый движок SQLite в памяти
@pytest.fixture(scope="session")
def test_engine():
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    return engine


# Создаём тестовую фабрику сессий
@pytest.fixture(scope="session")
def test_session_factory(test_engine):
    return async_sessionmaker(
        bind=test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
        autocommit=False,
    )


# Создаём и удаляем таблицы
@pytest.fixture(scope="session", autouse=True)
async def setup_and_teardown_tables(test_engine, test_session_factory):
    # Создаём все таблицы
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    # Удаляем таблицы
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


# Фикстура сессии для переопределения
@pytest.fixture()
async def override_get_session(test_session_factory):
    async with test_session_factory() as session:
        yield session


# Приложение с перехваченной зависимостью
@pytest.fixture()
def app(override_get_session) -> FastAPI:
    app = FastAPI()
    app.include_router(router)
    from app.core.models.db_helper import db_helper
    app.dependency_overrides[db_helper.session_getter] = lambda: override_get_session
    return app


# Клиент с транспортом
@pytest.fixture()
async def client(app: FastAPI) -> AsyncGenerator[AsyncClient, None]:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac


# event loop
@pytest.fixture(scope="session")
def event_loop():
    if sys.platform.startswith("win") and sys.version_info >= (3, 8):
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()
