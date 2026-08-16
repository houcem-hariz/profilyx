# ADR 004 — Deterministic scoring

## Status
Accepted

## Context
An opaque LLM score is neither testable nor defensible.

## Decision
Weights 50/15/15/10/10. Missing fields excluded + renormalization. Location = filter. Degree non-blocking. Gap threshold = 70.

## Consequences
Criteria frozen until W5; annotated pairs to evaluate the score.
