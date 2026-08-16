# Profilyx — Spike decisions

Date: 2026-08-16  
Status: **frozen for W1–W4** (possible revision in W5 only)

These 10 decisions are binding for the schema, scoring, and prompts.

| # | Question | Decision | Impact |
|---|---|---|---|
| 1 | Implicit skills (Django → Python)? | **No LLM inference.** Deterministic implication table in normalization only. | See `docs/normalization-implications.md`. |
| 2 | Blocking degree? | **Extracted, never blocking.** Mentioned in the gap without a heavy penalty. | Reduces artificial discrimination. |
| 3 | Languages in the score? | **Yes.** Hard criterion if `required: true` and profile level ≤ required − 2 CEFR steps. | Filters real language blockers. |
| 4 | Location? | **Filter**, not a sub-score. | Incompatible onsite → excluded / flagged, not a fake 70%. |
| 5 | Overqualification? | **Light asymmetric penalty.** | Missing XP hurts a lot; extra XP hurts little. |
| 6 | Weights? | Required 50 / nice-to-have 15 / seniority 15 / languages 10 / domain 10. | Frozen until W5. |
| 7 | Gap analysis threshold? | **Score < 70** → gaps + trainings. | Above: strengths only. |
| 8 | Internships / apprenticeships? | **Kept**, typed, filterable. | Richer dataset. |
| 9 | Salary? | **Extract if present, out of score.** | Too often missing. |
| 10 | Document language? | **English only** (CVs, offers, UI, taxonomy, docs). | Better embeddings + ESCO EN; English test CVs. |

## Dataset consequences

- Prefer an **EN** offer corpus, web/software domain, geographic diversity.
- Avoid a DE-heavy corpus with majority C1 German requirements.
- Remotive is OK locally (no public redistribution).
- Demo CVs: synthetic or translated into English.

## Open (non-blocking)

- Exact HF/Kaggle dataset, LLM provider, auth depth, deployment target.
