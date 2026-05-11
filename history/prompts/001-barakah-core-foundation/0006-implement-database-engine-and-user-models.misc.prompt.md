---
id: 0006
title: Implement database engine and user models
stage: misc
date: 2026-05-02T16:04:06+05:00
surface: codex-cli
model: gpt-5
feature: 001-barakah-core-foundation
branch: 001-barakah-core-foundation
user: waterprooffish99
command: IMPLEMENT STRICT MODE: DATABASE ENGINE & USER MODELS
labels: [database, sqlmodel, postgres, pydantic, user-model, strict-mode]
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
    change: updated (DATABASE_URL setting)
  - path: src/common/database.py
    change: created
  - path: src/user/models.py
    change: created
  - path: src/user/schemas.py
    change: created
  - path: .env.example
    change: updated
tests:
  - name: ruff-check-src
    result: PASS
    notes: `uv run ruff check src` passed.
  - name: user-model-schema-smoke
    result: PASS
    notes: `uv run python -c ...` instantiated User model and UserCreate/UserRead/UserUpdate schemas successfully.
---

## Prompt

I asked Codex to implement strict-mode database foundations and user modeling only. I required Codex to read constitution/spec/plan/tasks plus immutable DB and Pydantic boundary skills, then complete database engine/session setup and create strict user DB model and schemas without expanding scope.

## Response snapshot

Codex installed stable DB dependencies using `uv add sqlmodel psycopg`, wired `DATABASE_URL` into `Settings`, added `src/common/database.py` with SQLModel engine + `get_db_session` dependency, created `src/user/models.py` with UUID primary key and required fields (`name`, `cnic`, `risk_level`, `kyc_status`), and created strict DTOs (`UserCreate`, `UserRead`, `UserUpdate`) in `src/user/schemas.py` using `extra=forbid`.

## Outcome

- ✅ Impact: I now have the PostgreSQL connection foundation and injectable DB session dependency, plus strict User model/schemas ready for onboarding routes.
- 🧪 Tests: I ran Ruff on `src/` and a direct Python smoke check for model/schema instantiation; both passed.
- 📁 Files: 7 files updated/created for DB and user model boundaries.
- 🔁 Next prompts: Implement `T003` Ruff configuration file and then `T014/T015` auth logic and signup/login routes.
- 🧠 Reflection: Keeping settings-driven DB configuration plus strict DTO boundaries early reduces integration risk for upcoming service/router work.

## Evaluation notes (flywheel)

- Failure modes observed: `uv run` commands required escalation due sandbox restrictions on `~/.cache/uv`.
- Graders run and results (PASS/FAIL): Ruff PASS; smoke script PASS.
- Prompt variant (if applicable): v1-db-user-foundation
- Next experiment (smallest change to try): Add a tiny unit test file for schema validation edge cases (`extra` field rejection) to lock behavior.
