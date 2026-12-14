# Historia zmian

Format: [Keep a Changelog](https://keepachangelog.com/pl/1.1.0/), wersjonowanie [SemVer](https://semver.org/lang/pl/).

## [1.0.0] – 2026-12-14
### Dodano
- Moduł logowania: formularz `/login` (`login.html`, `login.js`) i endpoint `POST /api/login`.
- Walidacja loginu i hasła po stronie klienta i serwera, hasła przechowywane jako hash.
- Testy jednostkowe modułu logowania.

## [0.1.0]
### Dodano
- Aplikacja Flask + PostgreSQL w Docker Compose (dev/prod), `/health`, `/api/notes`, `/metrics`.
