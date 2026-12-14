# Historia zmian

Format: [Keep a Changelog](https://keepachangelog.com/pl/1.1.0/), wersjonowanie [SemVer](https://semver.org/lang/pl/).

## [1.0.1] – 2026-12-14
### Naprawiono
- Krytyczny błąd logowania: walidacja odrzucała hasła o długości dokładnie 8 znaków
  (warunek `<=` zamiast `<` w `app/auth.py` i `login.js`) – nie dało się zalogować kontem `admin`.
- Dodano testy regresyjne granicznej długości hasła.

## [1.0.0] – 2026-12-14
### Dodano
- Moduł logowania: formularz `/login` (`login.html`, `login.js`) i endpoint `POST /api/login`.
- Walidacja loginu i hasła po stronie klienta i serwera, hasła przechowywane jako hash.
- Testy jednostkowe modułu logowania.

## [0.1.0]
### Dodano
- Aplikacja Flask + PostgreSQL w Docker Compose (dev/prod), `/health`, `/api/notes`, `/metrics`.
