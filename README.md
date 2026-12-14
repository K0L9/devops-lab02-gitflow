# Notatnik – aplikacja webowa (Lab 2 – Gitflow)

Aplikacja Flask + PostgreSQL z Lab 1, rozwijana zgodnie z modelem **Gitflow**.

Wersja: **0.1.0** (wersja rozwojowa)

## Uruchomienie (dev)

```powershell
copy .env.example .env
docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
```

Endpointy: `GET /health`, `GET/POST /api/notes`, `GET /metrics`.
