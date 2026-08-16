# Profilyx — Project scope

**Tagline:** Your profile, your matches, and what still separates you from the role.

## 1. Goal

Profilyx is a platform where a user uploads a CV, gets a structured profile, and receives job offers ranked by fit score. For each offer, the platform explains **why** the score is what it is, what is missing from the profile, and which training courses would close the gap. A conversational assistant helps complete the profile through dialogue.

The differentiator is not matching itself: it is **explainability** (gap analysis + recommendations).

## 2. Constraints


| Constraint | Detail                                                         |
| ---------- | -------------------------------------------------------------- |
| Time       | 6 weeks                                                        |
| Team       | 2 developers                                                   |
| Data       | Fixed dataset (no live API in the product core)                |
| Domain     | Web development only                                           |
| Language   | **English only** (CVs, job posts, UI, taxonomy, documentation) |


## 3. Scope

### In scope (core)

- Offline ingestion pipeline: 200–500 offers normalized to structured JSON
- CV extraction → same structured schema as offers
- User validation / correction of the profile (human in the loop)
- Hybrid matching: vector preselection + structured scoring
- Deterministic gap analysis
- Training recommendations from an in-house catalogue
- LangGraph agent (chat) with 3–4 tools
- Simple web UI

### Stretch goals (priority order, only if core is done)

1. MCP server (job-search tools)
2. Provider-agnostic layer (LiteLLM / LangChain abstraction)
3. N8N workflow (refresh / notification)
4. Live job API integration

### Out of scope

CV generation / optimization, cover letters, application tracking, multilingual product, elaborate roles/permissions, market/salary analytics, fine-tuning, OCR on scanned CVs.

## 4. Agreed principles

1. **Shared CV / offer schema** — same skill vocabulary; the LLM extracts, the code computes.
2. **Separate extraction and normalization** — free text first, controlled mapping second.
3. **Strict extraction** — optional fields, temperature 0, mandatory `source` citation, reject if citation is absent from the text.
4. **No LLM arithmetic** for durations, proficiency levels, or scores.
5. **Missing field ≠ zero** — exclude and renormalize weights.
6. **Skills attached to experiences** (+ separate `declared_skills`).
7. **Human in the loop** — LangGraph interrupt node; the human always wins (`user_edited_fields`).
8. **No LLM skill inference** — deterministic implication table in normalization only (Django → Python, etc.).
9. **Keep the raw material** — `raw_text`, `raw_extraction`, `model_version`.

## 5. Scoring (frozen until W5)


| Sub-score           | Weight |
| ------------------- | ------ |
| Required skills     | 50     |
| Nice-to-have skills | 15     |
| Seniority           | 15     |
| Languages           | 10     |
| Domain              | 10     |


- **Location**: filter (not a score component).
- **Degree**: extracted, never blocking; mentioned in the gap without a heavy penalty.
- **Languages**: hard criterion if `required: true` and profile level ≤ required − 2 CEFR steps.
- **Overqualification**: light asymmetric penalty.
- **Gap analysis threshold**: score < **70** → show gaps + trainings.

## 6. Stack (proposal)

- Backend: FastAPI + LangGraph (Python)
- Frontend: Next.js
- Database: Postgres + pgvector
- Monorepo: `/api` + `/web`
- N8N / MCP: isolated stretch deliverables, not the core

## 7. Role split


| You (AI)                                                                       | Partner (web)                                                |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------ |
| Ingestion, prompts, embeddings, matching, scoring, agent, MCP/agnostic stretch | Auth, upload, profile CRUD, validation UI, offer list/detail |
|                                                                                | Training catalogue (CSV), annotated CV test set              |


**Shared in W1:** freeze API contracts.

## 8. Timeline


| Week | Milestone                            |
| ---- | ------------------------------------ |
| W1   | Foundations + freeze schema / API    |
| W2   | Offer pipeline                       |
| W3   | CV extraction + matching v1          |
| W4   | Scoring, gap, recommendations        |
| W5   | Agent + stretch — **feature freeze** |
| W6   | Stabilization, docs, demo            |


## 9. Main risks

Scope creep, score without ground truth, PDF parsing, hallucinated trainings, skill gap between partners, cost/latency from re-extractions.

**Hard rule:** offer extraction runs **once offline**; never at user-request time.

## 10. Success criteria

- Share of fields kept unchanged after user validation
- Precision / recall on the annotated test set
- Gap between computed score and human score (10–15 pairs)
- End-to-end latency + average cost per CV

## 11. GDPR (minimum)

Retention policy, profile deletion on request, disclosure of the LLM provider.