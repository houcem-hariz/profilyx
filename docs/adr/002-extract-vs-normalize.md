# ADR 002 — Separate extraction and normalization

## Status
Accepted

## Context
A single LLM pass over a closed vocabulary loses information and multiplies unmatched synonyms.

## Decision
1. Faithful extraction → `raw` + `source`.
2. Deterministic normalization (aliases + nearest neighbor + implication table).

## Consequences
Taxonomy can be replaced if `raw_text` is kept; normalization does not require AI expertise.
