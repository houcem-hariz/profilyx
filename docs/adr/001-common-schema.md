# ADR 001 — Shared CV / offer schema

## Status
Accepted

## Context
Matching, gap analysis, and recommendations must be explainable.

## Decision
Extract CVs and offers into sibling structured schemas (same `skills` / `languages` / `location`), with `required` on the offer side and skills attached to experiences on the CV side.

## Consequences
Deterministic score and gap; the LLM does not invent the final result.
