# Notatnik – aplikacja webowa (Lab 2 – Gitflow)

Aplikacja Flask + PostgreSQL z Lab 1, rozwijana zgodnie z modelem **Gitflow**.

Wersja: **1.0.1**

## Funkcje

- `GET /health` – status systemu i połączenia z bazą
- `GET/POST /api/notes` – notatki zapisywane w PostgreSQL
- `GET /metrics` – metryki Prometheusa
- **Moduł logowania** (od 1.0.0):
  - `GET /login` – formularz logowania (`app/static/login.html`, `login.js`)
  - `POST /api/login` – `{"username": "...", "password": "..."}` → 200 / 400 (walidacja) / 401
  - konto demonstracyjne: `admin` / `haslo123`

## Uruchomienie (dev)

```powershell
copy .env.example .env
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
# http://localhost:5000/login
```

Testy: `docker compose -f docker-compose.yml -f docker-compose.dev.yml --profile test run --rm -T tests`

## Model gałęzi (Gitflow)

| Gałąź | Rola |
|---|---|
| `main` | kod produkcyjny; każdy commit to wydanie oznaczone tagiem `vX.Y.Z` |
| `develop` | integracja ukończonych funkcjonalności |
| `feature/*` | nowa funkcjonalność, od `develop`, scalana do `develop` (`--no-ff`) |
| `release/vX.Y.Z` | przygotowanie wydania (wersja, dokumentacja), scalana do `main` i `develop` |
| `hotfix/*` | pilna poprawka produkcji, od `main`, scalana do `main` i `develop` |

Historia zmian: [CHANGELOG.md](CHANGELOG.md).
