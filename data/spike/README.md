# Spike dataset (Profilyx)

Manual gold annotations used to freeze the schema before coding.

## Contents

- `raw/jobs/` — 5 English job postings (including 1 invalid/empty)
- `raw/cvs/` — 2 synthetic English CVs (web domain)
- `annotated/` — expected structured JSON per document

## How to use

1. Treat annotated JSON as the expected extraction target for prompt eval.
2. Validate every `source` field is a substring of the corresponding raw text.
3. Do **not** expand scope based on these examples without updating `docs/schema.md`.

## Diversity covered

| Document | Why included |
|---|---|
| job-01 | Mid fullstack, clear required vs nice-to-have |
| job-02 | Senior remote frontend, explicit CEFR language |
| job-03 | Junior onsite backend, ambiguous "willingness to learn" |
| job-04 | DevOps/platform, OR-lists and German as plus |
| job-05 | Invalid empty description (`is_valid: false`) |
| cv-01 | Mid fullstack, practiced + declared skills |
| cv-02 | Junior frontend, Next.js implication case |
