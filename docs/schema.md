# Profilyx — Data schema v1

Source: annotation spike (August 2026). Document language: **English**.

## Principles

- Almost all fields are **optional** (`null` or empty list).
- Every extracted skill / language carries a **verbatim citation** (`source`).
- If `source` is not a substring of `raw_text` → **reject** the item.
- LLM extraction = free text (`raw`). Normalization = separate **deterministic** step.
- No LLM inference. Framework→language implications only via the static table (see `docs/normalization-implications.md`).

---

## Job offer (`JobPosting`)

```json
{
  "source_id": "spike:job-01-fullstack",
  "raw_text": "...",
  "is_valid": true,
  "title": "Full Stack Engineer",
  "company": "Acme Corp",
  "location": {
    "city": "London",
    "country": "GB",
    "remote": "hybrid"
  },
  "contract_type": "permanent",
  "experience_years": { "min": 3, "max": 5 },
  "education_level": "bachelor",
  "languages": [
    {
      "code": "en",
      "level": "C1",
      "required": true,
      "source": "Fluent English required"
    }
  ],
  "skills": [
    {
      "raw": "React",
      "required": true,
      "source": "Strong experience with React"
    },
    {
      "raw": "Docker",
      "required": false,
      "source": "Docker is a nice to have"
    }
  ],
  "salary": null
}
```

### Fields

| Field | Type | Notes |
|---|---|---|
| `source_id` | string | Stable source identifier |
| `raw_text` | string | Raw posting text |
| `is_valid` | bool | `false` if useful description < 200 characters |
| `title` | string \| null | |
| `company` | string \| null | |
| `location.city` | string \| null | |
| `location.country` | string \| null | ISO 3166-1 alpha-2 |
| `location.remote` | `onsite` \| `hybrid` \| `remote` \| null | |
| `contract_type` | `permanent` \| `contract` \| `internship` \| `apprenticeship` \| `freelance` \| null | |
| `experience_years.min/max` | number \| null | Ranges allowed |
| `education_level` | string \| null | Extracted, **never blocking** in the score |
| `languages[]` | object | CEFR; never mixed into `skills` |
| `skills[].raw` | string | Free text before normalization |
| `skills[].required` | bool | Required vs nice-to-have |
| `skills[].source` | string | Verbatim citation |
| `salary` | object \| null | Extract if present, **out of score** |

### Useful enums

- `remote`: `onsite` | `hybrid` | `remote`
- CEFR: `A1` | `A2` | `B1` | `B2` | `C1` | `C2`

---

## CV (`CandidateProfile`)

```json
{
  "raw_text": "...",
  "raw_extraction": {},
  "model_version": "gpt-4.1-mini@prompt-v1",
  "profile": {
    "title": "Full Stack Developer",
    "location": {
      "city": "Lyon",
      "country": "FR",
      "remote": "hybrid"
    },
    "experiences": [
      {
        "title": "Full Stack Developer",
        "company": "Acme",
        "start_date": "2022-03",
        "end_date": null,
        "skills_raw": [
          {
            "raw": "React 18",
            "source": "Rewrote the frontend in React 18"
          }
        ]
      }
    ],
    "declared_skills": [
      {
        "raw": "Docker",
        "source": "Skills: Docker, Kubernetes"
      }
    ],
    "languages": [
      {
        "code": "en",
        "level": "B2",
        "source": "Professional English"
      }
    ],
    "education": [
      {
        "degree": "Master in Computer Science",
        "school": "University of Lyon",
        "year": 2020
      }
    ],
    "user_edited_fields": []
  }
}
```

### CV rules

- Dates: `YYYY-MM`; `end_date: null` = current role. **Never** compute duration in the LLM.
- Skills are **attached to experiences**; `declared_skills` = free list at the end of the CV.
- `user_edited_fields`: paths touched by the human — **never overwritten** by re-extraction.
- Soft skills excluded (team player, proactive, etc.).

---

## Annotation rules (→ future extraction prompt)

1. **Scope** — Extract only from requirements / responsibilities / qualifications. Ignore: about the company, benefits, DEI statements, SEO keyword dumps, “don’t meet every requirement? apply anyway”.
2. **Mandatory citation** — Every skill/language has a verbatim `source`; otherwise reject.
3. **Required vs nice-to-have**
   - Required: required, must, mandatory, non-negotiable, mastery of, Requirements section.
   - Nice-to-have: nice to have, a plus, bonus, ideally, preferably, appreciated.
   - **Ambiguous → nice-to-have** (underestimate blockers).
4. **Granularity** — One bullet may contain several skills with different statuses → extract clause by clause.
5. **Soft skills excluded**.
6. **Languages separate** — always in `languages`. Approximate mapping: fluent→C1, professional→B2, conversational→B1, basic→A2.
7. **Offer validity** — useful description < 200 characters → `is_valid: false`, no LLM call.

---

## Storage (proposal)

- Postgres; profile / offer in a `jsonb` column.
- Indexed columns only for filters: `user_id`, `is_valid`, `remote`, `country`, embeddings.
- Always keep `raw_text` + `raw_extraction` + `model_version`.
