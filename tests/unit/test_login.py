"""Testy jednostkowe modułu logowania."""
import pytest

from app import create_app


@pytest.fixture
def client():
    return create_app({"TESTING": True, "APP_ENV": "test"}).test_client()


def test_login_page_is_served(client):
    resp = client.get("/login")
    assert resp.status_code == 200
    assert b"Logowanie" in resp.data


def test_missing_data_returns_400(client):
    resp = client.post("/api/login", json={})
    assert resp.status_code == 400
    assert len(resp.get_json()["errors"]) == 2


def test_invalid_username_returns_400(client):
    resp = client.post("/api/login", json={"username": "a!", "password": "bardzodlugiehaslo"})
    assert resp.status_code == 400


def test_wrong_password_returns_401(client):
    resp = client.post("/api/login", json={"username": "admin", "password": "zlehaslo123"})
    assert resp.status_code == 401


# --- testy regresyjne dla hotfix/fix-login-error (v1.0.1) ---

def test_password_with_exact_min_length_passes_validation(client):
    """Hasło o długości dokładnie MIN_PASSWORD_LENGTH (8) musi być akceptowane."""
    resp = client.post("/api/login", json={"username": "admin", "password": "x" * 8})
    assert resp.status_code == 401          # walidacja OK, tylko złe hasło


def test_demo_account_can_log_in(client):
    resp = client.post("/api/login", json={"username": "admin", "password": "haslo123"})
    assert resp.status_code == 200
    assert resp.get_json()["user"] == "admin"


def test_too_short_password_is_still_rejected(client):
    resp = client.post("/api/login", json={"username": "admin", "password": "x" * 7})
    assert resp.status_code == 400
