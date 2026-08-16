# Implication table (normalization)

**Rule:** no LLM inference. After free-text extraction, normalization may **add** derived skills via this table, marked `inferred: true` and weighted lower in the score.

## Web / frontend

| raw (normalized) | implies |
|---|---|
| React | JavaScript |
| Next.js | React |
| Next.js | JavaScript |
| Vue | JavaScript |
| Nuxt | Vue |
| Nuxt | JavaScript |
| Angular | TypeScript |
| Angular | JavaScript |
| Svelte | JavaScript |
| Redux | React |
| React Native | React |
| React Native | JavaScript |

## Backend / frameworks

| raw (normalized) | implies |
|---|---|
| Django | Python |
| Flask | Python |
| FastAPI | Python |
| Laravel | PHP |
| Symfony | PHP |
| Rails / Ruby on Rails | Ruby |
| Spring | Java |
| Spring Boot | Java |
| NestJS | TypeScript |
| NestJS | Node.js |
| Express | Node.js |
| Express | JavaScript |

## Data / infra

| raw (normalized) | implies |
|---|---|
| PostgreSQL | SQL |
| MySQL | SQL |
| MariaDB | SQL |
| Prisma | TypeScript |
| TypeORM | TypeScript |
| Sequelize | JavaScript |
| Kubernetes | Docker |
| Gatsby | React |

## Application rules

1. Apply recursively to a fixed point (Next.js → React → JavaScript).
2. Never overwrite a skill already present under the same normalized key.
3. Store `inferred: true` + `inferred_from` for traceability.
4. Scoring: reduced weight (proposal 0.5×).
5. Any table change requires a PR review.
