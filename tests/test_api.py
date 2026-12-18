import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base
from app.dependencies import get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL,
                       connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False,
                                   bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def register_and_login():
    res = client.post("/auth/register", json={
        "username": "testuser",
        "password": "testpass"
    })
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_session():
    headers = register_and_login()
    res = client.post("/chat/session", headers=headers)
    assert res.status_code == 200
    assert "id" in res.json()


def test_send_message_saves_both():
    headers = register_and_login()
    session_id = client.post("/chat/session", headers=headers).json()["id"]
    res = client.post("/chat/message", headers=headers, json={
        "session_id": session_id,
        "text": "привет"
    })
    assert res.status_code == 200
    history = client.get(f"/chat/history/{session_id}", headers=headers).json()
    assert len(history) == 2
    assert history[0]["sender"] == "user"
    assert history[1]["sender"] == "bot"


def test_get_history():
    headers = register_and_login()
    session_id = client.post("/chat/session", headers=headers).json()["id"]
    client.post("/chat/message", headers=headers, json={
        "session_id": session_id,
        "text": "оплата"
    })
    res = client.get(f"/chat/history/{session_id}", headers=headers)
    assert res.status_code == 200
    assert len(res.json()) == 2
