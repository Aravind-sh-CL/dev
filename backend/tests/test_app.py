import pytest

import app as backend


@pytest.fixture
def client():
    original_users = list(backend.users)
    yield backend.app.test_client()
    backend.users[:] = original_users


NEW_USER = {"username": "test", "email": "test@example.com", "password": "pw-for-test"}


def test_dashboard(client):
    response = client.get("/dashboard")

    assert response.status_code == 200
    assert response.get_json()["success"] is True


def test_register_then_login(client):
    assert client.post("/register", json=NEW_USER).status_code == 201

    response = client.post("/login", json=NEW_USER)

    assert response.status_code == 200


def test_login_with_wrong_password(client):
    client.post("/register", json=NEW_USER)

    response = client.post("/login", json={**NEW_USER, "password": "wrong"})

    assert response.status_code == 401


def test_register_requires_all_fields(client):
    assert client.post("/register", json={"username": "test"}).status_code == 400


def test_register_rejects_duplicate_username(client):
    client.post("/register", json=NEW_USER)

    response = client.post("/register", json={**NEW_USER, "email": "other@example.com"})

    assert response.status_code == 400
