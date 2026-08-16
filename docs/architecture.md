# Profilyx — Architecture

This document describes the application modules, how they communicate, and the main happy-path scenarios.

Related docs: [scope.md](scope.md) · [schema.md](schema.md) · [api-contract.md](api-contract.md)

---

## 1. Module map (C4-style container view)

```mermaid
flowchart TB
  subgraph Client["Client"]
    WEB["Web UI<br/>Next.js<br/>Auth · Upload · Profile · Offers · Chat"]
  end

  subgraph API["API layer — FastAPI"]
    GW["HTTP API /api/v1<br/>Auth · CVs · Profile · Offers · Chat"]
  end

  subgraph Core["Domain modules — Python"]
    AUTH["Auth module<br/>Register / login / JWT"]
    CVS["CV storage module<br/>Upload · store PDF · metadata"]
    EXT["Extraction module<br/>LLM structured extract + source citations"]
    NORM["Normalization module<br/>Aliases · implications table · controlled vocabulary"]
    MATCH["Matching module<br/>Vector preselect + deterministic score"]
    GAP["Gap analysis module<br/>Missing skills · notes"]
    TRAIN["Training recommender<br/>Catalogue join on missing skills"]
    AGENT["Agent module<br/>LangGraph · tools · HITL interrupt"]
  end

  subgraph Data["Data layer"]
    PG[("Postgres + pgvector<br/>users · profiles jsonb · offers · embeddings · cvs")]
    FILES[("File storage<br/>local disk or object store<br/>PDF binaries")]
    CAT[("Training catalogue<br/>CSV / table")]
    JOBS[("Offer dataset<br/>fixed offline corpus")]
  end

  subgraph External["External optional / stretch"]
    LLM["LLM provider<br/>via abstraction"]
    MCP["MCP server<br/>stretch"]
    N8N["N8N workflows<br/>stretch"]
  end

  WEB -->|HTTPS JSON / multipart| GW
  GW --> AUTH
  GW --> CVS
  GW --> EXT
  GW --> MATCH
  GW --> GAP
  GW --> TRAIN
  GW --> AGENT

  EXT --> NORM
  MATCH --> NORM
  GAP --> MATCH
  TRAIN --> GAP
  TRAIN --> CAT
  AGENT --> MATCH
  AGENT --> GAP
  AGENT --> TRAIN
  AGENT --> EXT

  AUTH --> PG
  CVS --> PG
  CVS --> FILES
  EXT --> PG
  EXT --> LLM
  NORM --> PG
  MATCH --> PG
  GAP --> PG
  TRAIN --> PG
  AGENT --> PG

  JOBS -.->|offline ingestion W2| EXT
  MCP -.->|stretch| MATCH
  N8N -.->|stretch| JOBS
```

### Module roles

| Module | Responsibility | Owns / does not own |
|---|---|---|
| **Web UI** | Screens, forms, mocks early on, display of score/gap | Does not compute scores |
| **HTTP API** | Auth boundary, validation, orchestration of use cases | Thin; no business formulas buried only here |
| **Auth** | Users, passwords/tokens | Identity only |
| **CV storage** | Accept PDF, persist file + status | No LLM parsing in W1 |
| **Extraction** | Free-text → structured JSON + `source` citations | Does not score or normalize vocabulary |
| **Normalization** | Map `raw` → controlled skills; implication table | Deterministic; no LLM |
| **Matching** | Location filter, vector shortlist, weighted score | Deterministic after structured inputs |
| **Gap analysis** | Required/nice-to-have diffs + notes | Trigger trainings when score &lt; 70 |
| **Training recommender** | Join missing skills → catalogue rows | Never invent courses via LLM |
| **Agent (LangGraph)** | Chat, tools, profile completion, HITL interrupt | Does not invent scores |
| **Postgres / pgvector** | Users, jsonb profiles/offers, embeddings | Source of truth for structured data |
| **File storage** | PDF binaries | Separated from jsonb |
| **Offline job corpus** | Fixed EN web offers | Ingested once offline |

---

## 2. How modules communicate

```mermaid
flowchart LR
  WEB["Web"] -->|REST Bearer token| API["FastAPI"]
  API -->|SQL / jsonb| PG[("Postgres")]
  API -->|read/write files| FS[("Files")]
  API -->|extract prompts| LLM["LLM"]
  API -->|read| CAT[("Catalogue")]

  subgraph Sync["Request / response path"]
    WEB
    API
  end

  subgraph Offline["Batch / offline path"]
    ING["Ingestion CLI / script"] --> EXT2["Extract + normalize offers"]
    EXT2 --> PG
  end
```

**Rules of communication**

1. **Browser talks only to the HTTP API** — never to the LLM or DB directly.
2. **Scoring / gap / trainings are server-side** — UI only displays contract fields.
3. **Offer extraction is offline** — not on each user request.
4. **CV extraction is async-friendly** — status `uploaded → extracting → extracted`.
5. **Agent calls internal tools** (search offers, get gap, suggest profile patch) — same domain modules as REST, not a parallel stack.

---

## 3. Runtime sequence — module collaboration (target state)

```mermaid
sequenceDiagram
  autonumber
  participant U as User
  participant W as Web UI
  participant A as API
  participant C as CV storage
  participant E as Extraction
  participant N as Normalization
  participant M as Matching
  participant G as Gap
  participant T as Trainings
  participant DB as Postgres

  U->>W: Register / login
  W->>A: POST /auth/login
  A->>DB: verify user
  A-->>W: access_token

  U->>W: Upload CV PDF
  W->>A: POST /cvs
  A->>C: store file + row
  C->>DB: status=uploaded
  A-->>W: cv_id

  Note over A,E: W3+ extraction
  A->>E: extract structured profile
  E->>N: normalize skills
  N->>DB: profile jsonb (respect user_edited_fields)

  U->>W: Open offers
  W->>A: GET /offers
  A->>M: filter + score vs profile
  M->>DB: offers + embeddings
  A-->>W: ranked list

  U->>W: Open offer detail score under 70
  W->>A: GET /offers/{id}
  A->>G: compute gap
  A->>T: recommend from catalogue
  A-->>W: score + gap + trainings
```

---

## 4. Nominal scenarios

### S1 — Register, login, upload CV (W1 happy path)

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant DB
  participant Files

  User->>Web: Create account
  Web->>API: POST /auth/register
  API->>DB: insert user
  API-->>Web: token

  User->>Web: Select PDF
  Web->>API: POST /cvs multipart
  API->>Files: save PDF
  API->>DB: cv row status=uploaded
  API-->>Web: 201 cv summary
  Web-->>User: Upload confirmed
```

**Success:** user is authenticated; CV appears in list; profile may still be `empty`.  
**No LLM in W1.**

---

### S2 — Edit profile manually (human wins)

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant DB

  User->>Web: Edit title and location
  Web->>API: PATCH /profile
  Note over Web,API: body includes user_edited_fields
  API->>DB: merge profile + union edited paths
  API-->>Web: updated profile
  Web-->>User: Profile saved
```

**Success:** fields persist; later re-extraction must not overwrite `user_edited_fields`.

---

### S3 — Browse offers without a complete profile

```mermaid
flowchart TD
  A[User opens Offers] --> B{Profile empty?}
  B -->|yes| C[API returns offers with score null]
  B -->|no| D[API filters by location then scores]
  C --> E[UI shows list without ranking emphasis]
  D --> F[UI shows score and score_band]
  E --> G[User can still open detail]
  F --> G
```

**Success:** browsing is never blocked by incomplete profile (per API contract).

---

### S4 — Offer detail with gap and trainings (score under 70)

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant Match
  participant Gap
  participant Train
  participant Cat as Catalogue

  User->>Web: Open offer
  Web->>API: GET /offers/{id}
  API->>Match: compute score + subscores
  Match-->>API: score=62
  API->>Gap: diff required / nice-to-have
  Gap-->>API: missing skills
  API->>Train: map missing skills
  Train->>Cat: lookup
  Cat-->>Train: courses
  Train-->>API: trainings[]
  API-->>Web: detail payload
  Web-->>User: Show why + what to learn
```

**Success:** user sees explainable gap; trainings come from catalogue only.

---

### S5 — Offline offer ingestion (W2 operator path)

```mermaid
flowchart LR
  RAW[Fixed EN job files] --> CLI[Ingestion script]
  CLI --> EXT[LLM extract once]
  EXT --> NORM[Normalize]
  NORM --> VAL{is_valid?}
  VAL -->|no| SKIP[Skip / flag]
  VAL -->|yes| DB[(Postgres offers + embeddings)]
```

**Success:** 200–500 valid offers queryable; no per-request re-extraction.

---

### S6 — Chat completes profile with HITL (W5)

```mermaid
sequenceDiagram
  actor User
  participant Web
  participant API
  participant Agent
  participant DB

  User->>Web: "I prefer remote EU roles"
  Web->>API: POST /chat/.../messages
  API->>Agent: run LangGraph turn
  Agent->>Agent: tool suggest profile patch
  Agent-->>API: interrupt profile_validation
  API-->>Web: interrupt payload
  Web-->>User: Confirm location preference
  User->>Web: Approve
  Web->>API: POST .../resume
  API->>DB: PATCH profile + user_edited_fields
  API-->>Web: assistant confirmation
```

**Success:** profile updated only after user approval; human remains source of truth.

---

## 5. Deployment topology (local W1)

```mermaid
flowchart TB
  subgraph Host["Developer machine"]
    WEB["Next.js :3000"]
    API["FastAPI :8000"]
    PG[("Postgres :5432 + pgvector")]
    VOL["./storage/cvs"]
  end
  WEB --> API
  API --> PG
  API --> VOL
```

Stretch later: MCP alongside API; N8N as a separate process writing into the same DB/corpus.

---

## 6. What to draw in the oral defense

1. **Module map** (section 1) — show separation LLM extract vs deterministic score.  
2. **S4 sequence** — your differentiator (explainable gap + catalogue).  
3. **S6** — human-in-the-loop / LangGraph interrupt.

Keep stretch boxes (MCP, N8N) visually secondary so the jury sees a focused core.
