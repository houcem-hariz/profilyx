# Frontend auth handoff

Backend auth is ready for the web partner.

## Run API

```bash
cd api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Ensure a `.env` exists at the repo root (copy from `.env.example`).

**Preferred (Postgres + Docker):**

```bash
# from repo root, after Docker Desktop is running
docker compose up -d db
```

`.env` should contain:

```env
DATABASE_URL=postgresql+psycopg://profilyx:profilyx@localhost:5432/profilyx
```

Without Docker (fallback):

```env
DATABASE_URL=sqlite:///./profilyx_dev.db
```

## Endpoints

Base: `http://localhost:8000/api/v1`

| Method | Path | Auth |
|---|---|---|
| POST | `/auth/register` | no |
| POST | `/auth/login` | no |
| POST | `/auth/logout` | Bearer |
| GET | `/auth/me` | Bearer |

## Frontend rules (ADR 008)

- Store `access_token` in `localStorage` key `profilyx_access_token`
- Send `Authorization: Bearer <token>`
- Clear token on logout or HTTP 401

## Quick checks

OpenAPI UI: http://localhost:8000/docs

Register body:

```json
{ "email": "dev@example.com", "password": "password123" }
```

Then call `/auth/me` with the returned `access_token`.
