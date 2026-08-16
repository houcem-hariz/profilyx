# ADR 005 — FastAPI + LangGraph + Next.js + pgvector

## Status
Accepted

## Context
Avoid tool sprawl as the product core.

## Decision
Monorepo `/api` + `/web`. Postgres + pgvector. MCP/N8N = isolated stretch goals.

## Consequences
API contracts frozen in W1 to unblock the frontend partner.
