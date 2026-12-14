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
