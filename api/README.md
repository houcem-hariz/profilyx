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
