from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models import User


def test_register_password_mismatch(client: TestClient, unique_email: str) -> None:
    r = client.post(
        "/api/auth/register",
        json={
            "email": unique_email,
            "password": "secretsecret",
            "password_confirm": "othersecret",
        },
    )
    assert r.status_code == 400


def test_register_login_me_rotate_activate(client: TestClient, db_session: Session, unique_email: str) -> None:
    password = "secretsecret"
    r = client.post(
        "/api/auth/register",
        json={
            "email": unique_email,
            "password": password,
            "password_confirm": password,
        },
    )
    assert r.status_code == 201

    user = db_session.query(User).filter(User.email == unique_email).one()
    assert user.activation_key

    r_login = client.post("/api/auth/login", json={"email": unique_email, "password": password})
    assert r_login.status_code == 200
    token = r_login.json()["access_token"]

    me = client.get("/api/users/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["activation_key"] == user.activation_key

    key = user.activation_key

    act = client.post("/api/activate-key", json={"activation_key": key})
    assert act.status_code == 200
    body = act.json()
    assert "host" in body and "port" in body and "protocol" in body

    db_session.expire_all()
    user_after = db_session.query(User).filter(User.email == unique_email).one()
    assert user_after.activation_key is None

    act2 = client.post("/api/activate-key", json={"activation_key": key})
    assert act2.status_code == 401
