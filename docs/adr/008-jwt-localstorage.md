# ADR 008 - JWT in localStorage (W1)

## Status
Accepted

## Context
The web app is a custom Next.js client calling the FastAPI auth endpoints. We need a simple session mechanism for the partner to implement auth UI quickly.

Alternatives considered: Keycloak / external IdP (out of scope), Auth.js with cookies (extra learning), httpOnly cookies (better XSS posture, more wiring).

## Decision
- Backend issues a Bearer JWT (`access_token`).
- Frontend stores it in `localStorage` under a single key (e.g. `profilyx_access_token`).
- Send `Authorization: Bearer <token>` on API calls.
- Clear token on logout and on `401`.

## Consequences
- Fast to implement and aligned with the API contract.
- XSS can steal the token; mitigate with front hygiene and short token TTL.
- Logout is client-side discard for stateless JWT (server does not maintain a denylist in W1).
- Can migrate to httpOnly cookies later without changing resource endpoints.
