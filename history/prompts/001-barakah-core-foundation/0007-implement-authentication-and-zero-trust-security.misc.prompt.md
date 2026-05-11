---
id: 0007
title: Implement authentication and zero trust security
stage: misc
date: 2026-05-02T16:10:15+05:00
surface: codex-cli
model: gpt-5
feature: 001-barakah-core-foundation
branch: 001-barakah-core-foundation
user: waterprooffish99
command: IMPLEMENT STRICT MODE: AUTHENTICATION & ZERO TRUST SECURITY
labels: [auth, jwt, bcrypt, zero-trust, fastapi, security]
links:
  spec: specs/001-barakah-core-foundation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - path: pyproject.toml
    change: updated dependencies
  - path: uv.lock
    change: updated lockfile
  - path: src/common/settings.py
    change: updated JWT settings and secret constraints
  - path: src/user/models.py
    change: added hashed_password field
  - path: src/user/schemas.py
    change: added password to UserCreate and ORM mapping for UserRead
  - path: src/auth/utils.py
    change: created password hashing and JWT encode/decode utilities
  - path: src/auth/dependencies.py
    change: created get_current_user JWT protection dependency
  - path: src/auth/router.py
    change: created signup/login/me routes
  - path: src/main.py
    change: included auth router and startup DB init
  - path: .env.example
    change: updated with JWT configuration
tests:
  - name: ruff-check-src
    result: PASS
    notes: `uv run ruff check src` passed.
  - name: auth-flow-smoke
    result: PASS
    notes: `uv run python - <<PY ...` passed signup -> login -> /auth/me with TestClient.
---

## Prompt

I asked Codex to implement strict-mode authentication and route protection only. I required Codex to follow the constitution/spec/plan/tasks plus auth, router, and error-handling skills, then implement password hashing, JWT generation/validation, signup/login endpoints, and `get_current_user` dependency under Zero Trust constraints.

## Response snapshot

Codex installed stable crypto dependencies using `uv add bcrypt pyjwt` and added `httpx` to run the requested TestClient flow. Codex implemented `src/auth/utils.py` for bcrypt hashing and JWT encode/decode with strict claim validation (`sub`, `iss`, `aud`, `iat`, `exp`), updated settings to load JWT secret/algorithm/TTL/issuer/audience from environment, updated the User model to persist `hashed_password`, implemented `/auth/signup` and `/auth/login` in a thin router, and added `get_current_user` in `src/auth/dependencies.py` to enforce bearer-token validation and user lookup.

## Outcome

- ✅ Impact: I now have end-to-end authentication with secure password storage, signed JWT access tokens, and protected route access via `get_current_user`.
- 🧪 Tests: I ran Ruff and a full signup -> login -> protected route smoke flow using FastAPI TestClient.
- 📁 Files: Core auth/security files were added/updated across `src/auth`, `src/user`, and shared settings.
- 🔁 Next prompts: Implement `T016/T017` (KYC service and user routes) and wire role-aware authorization where required.
- 🧠 Reflection: The key hardening step was strict JWT claim validation plus minimum secret length enforcement in settings.

## Evaluation notes (flywheel)

- Failure modes observed: TestClient initially failed because `httpx` was missing; model-to-schema validation needed `from_attributes=True` for `UserRead`.
- Graders run and results (PASS/FAIL): Ruff PASS; auth flow PASS.
- Prompt variant (if applicable): v1-auth-zero-trust
- Next experiment (smallest change to try): Add negative-case tests for expired/invalid/audience-mismatched JWT tokens.
