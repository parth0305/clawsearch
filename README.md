# ClawSearch (self-hosted)

A small, self-hosted search API built on **SearXNG**.

- Runs locally via **Docker Compose**
- Protects the API with an **API key**
- Returns **JSON** output from SearXNG

> Why this exists: If you want a “SerpAPI-like” *interface* but self-hosted, this gives you a clean API endpoint. You run it on your own machine/VPS.

## Quickstart

### 1) Prereqs
- Docker Desktop (or Docker Engine) installed

### 2) Configure

```bash
cd clawsearch
cp .env.example .env
# edit .env and set a strong CLAWSEARCH_API_KEY
```

### 3) Run

```bash
docker compose up -d
```

### 4) Test

```bash
curl "http://localhost:8088/v1/search?query=bitcoin" \
  -H "X-API-Key: $(grep CLAWSEARCH_API_KEY .env | cut -d= -f2)" | head
```

## API

### GET /v1/search
Query params:
- `query` (string, required)

Headers:
- `X-API-Key: <your key>`

Response:
- Pass-through JSON from SearXNG (`format=json`).

## Services
- `searxng` on `localhost:8080`
- `clawsearch-api` on `localhost:8088`
- `redis` internal (used by searxng if enabled)

## Notes / Production
- By default we bind to `127.0.0.1` only (local machine). If you expose this publicly, add:
  - HTTPS + reverse proxy (Caddy/Nginx)
  - rate limiting
  - monitoring/logging
  - strict ToS compliance for upstream engines

## License
MIT
