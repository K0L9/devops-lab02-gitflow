"""
Moduł logowania użytkownika (feature/login-module).

- GET  /login       – formularz logowania (static/login.html + login.js)
- POST /api/login   – walidacja danych i sprawdzenie hasła

Użytkownicy są zapisani w pamięci (demo) – hasła przechowujemy wyłącznie jako hash.
"""
import re

from flask import Blueprint, current_app, jsonify, request
from werkzeug.security import check_password_hash, generate_password_hash

auth_bp = Blueprint("auth", __name__)

MIN_PASSWORD_LENGTH = 8
USERNAME_RE = re.compile(r"^[A-Za-z0-9_.]{3,32}$")

# Konto demonstracyjne: admin / haslo123
USERS = {
    "admin": generate_password_hash("haslo123"),
}


def validate_credentials(username: str, password: str) -> list[str]:
    """Zwraca listę błędów walidacji (pusta lista = dane poprawne)."""
    errors = []
    if not USERNAME_RE.match(username):
        errors.append("Login: 3-32 znaki, litery, cyfry, '_' lub '.'")
    if len(password) < MIN_PASSWORD_LENGTH:          # hotfix: było "<=" (odrzucało 8 znaków)
        errors.append(f"Hasło musi mieć co najmniej {MIN_PASSWORD_LENGTH} znaków")
    return errors


@auth_bp.get("/login")
def login_page():
    return current_app.send_static_file("login.html")


@auth_bp.post("/api/login")
def login():
    data = request.get_json(silent=True) or {}
    username = str(data.get("username", "")).strip()
    password = str(data.get("password", ""))

    errors = validate_credentials(username, password)
    if errors:
        return jsonify({"errors": errors}), 400

    pw_hash = USERS.get(username)
    if pw_hash is None or not check_password_hash(pw_hash, password):
        return jsonify({"errors": ["Nieprawidłowy login lub hasło"]}), 401

    return jsonify({"message": f"Zalogowano jako {username}", "user": username}), 200
