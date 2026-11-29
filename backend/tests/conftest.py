"""Pytest fixtures and test database setup for Sentinel Lens backend tests."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings
from app.core.security import create_demo_token
from app.main import app
from app.models.database import Base, get_db


# Use in-memory SQLite database for isolated test execution
TEST_DB_URL = "sqlite:///:memory:"
test_engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture
def anyio_backend():
    """Pin async tests to asyncio; trio is an undeclared optional dependency."""
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
def setup_test_database():
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def db_session():
    connection = test_engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def operator_token():
    return create_demo_token(user_id="test-operator", role="operator")


@pytest.fixture
def viewer_token():
    return create_demo_token(user_id="test-viewer", role="viewer")


@pytest.fixture
def admin_token():
    return create_demo_token(user_id="test-admin", role="admin")
