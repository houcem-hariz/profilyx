# profilyx

Intelligent CV / job-offer matching assistant with missing-skills analysis.

**Tagline:** Your profile, your matches, and what still separates you from the role.

## Documentation

| Document | Role |
|---|---|
| [docs/api-contract.md](docs/api-contract.md) | Frozen HTTP API contract (W1) |
| [docs/architecture.md](docs/architecture.md) | Modules, communication, nominal scenarios |
| [docs/scope.md](docs/scope.md) | Scope, timeline, principles |
| [docs/schema.md](docs/schema.md) | CV / offer schema + annotation rules |
| [docs/spike-questions.md](docs/spike-questions.md) | 10 frozen decisions |
| [docs/normalization-implications.md](docs/normalization-implications.md) | Deterministic implication table |
| [docs/adr/](docs/adr/) | Architecture decision records |
| [data/spike/](data/spike/) | Gold annotation set (5 offers + 2 CVs) |
| [docs/frontend-auth-handoff.md](docs/frontend-auth-handoff.md) | Auth backend handoff for web partner |

## Repository layout

```
api/     FastAPI backend
web/     Next.js frontend
docs/    Product and technical docs
data/    Spike / datasets
```

## Quick start (W1)

### 0. Environment

```bash
copy .env.example .env
```

### 1. Database (Docker Desktop required)

Docker was not detected on this machine at scaffold time. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/), then:

```bash
docker compose up -d db
```

Postgres + pgvector on `localhost:5432` (see `.env`).

### 2. API

```bash
cd api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

- Health: http://localhost:8000/api/v1/health
- OpenAPI: http://localhost:8000/docs

Route stubs from the API contract return `501` until implemented (except `/health`).

### 3. Web

```bash
cd web
copy .env.local.example .env.local
npm install
npm run dev
```

App: http://localhost:3000

## Status

W1 foundations scaffold is in place. **Auth backend is implemented** (register/login/logout/me).
Next for API: CV upload + profile CRUD. Partner: auth frontend.

## Language

English only for product, data, and documentation.
