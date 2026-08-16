# ADR 003 — jsonb storage + raw material

## Status
Accepted

## Context
The schema will evolve in W1–W3. User corrections are not regenerable.

## Decision
`jsonb` + always keep `raw_text` / `raw_extraction` / `model_version` + `user_edited_fields` (human wins).

## Consequences
Offline re-derivation is possible; no heavy relational migration before W4.
