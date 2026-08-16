# Profilyx API

FastAPI backend. Contract: [`../docs/api-contract.md`](../docs/api-contract.md).

## Setup

```bash
cd api
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
copy ..\.env.example ..\.env
```

## Run

Postgres (requires Docker Desktop):

```bash
docker compose up -d db
```

API:

```bash
cd api
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Health: http://localhost:8000/api/v1/health  
OpenAPI: http://localhost:8000/docs

## Auth endpoints

Implemented against `docs/api-contract.md`:

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/logout` (requires Bearer token, returns 204)
- `GET /api/v1/auth/me` (requires Bearer token)

Frontend stores `access_token` in `localStorage` (ADR 008).

### Without Docker (temporary)

```bash
# in repo root .env
DATABASE_URL=sqlite:///./api/profilyx_dev.db
```

Prefer Postgres via Docker for the real W1 setup shared with your partner.
