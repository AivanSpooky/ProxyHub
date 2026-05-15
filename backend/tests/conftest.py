import uuid
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app.db.session import SessionLocal
from app.main import app


@pytest.fixture(autouse=True)
def mute_activation_email(monkeypatch: pytest.MonkeyPatch) -> None:
    mock_task = MagicMock()
    mock_task.delay = MagicMock(return_value=None)
    monkeypatch.setattr("app.tasks.email_tasks.send_activation_email_task", mock_task)


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture()
def db_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def unique_email() -> str:
    return f"user_{uuid.uuid4().hex}@example.com"
