---
id: "0014"
title: "Implement strict mode universal audit service"
stage: "misc"
date: "2026-05-11"
surface: "codex-cli"
model: "gpt-5"
feature: "001-barakah-core-foundation"
branch: "001-barakah-core-foundation"
user: "local-user"
command: "manual implementation"
labels: [audit, middleware, immutable-db, security, strict-mode]
links:
  spec: "specs/001-barakah-core-foundation/spec.md"
  ticket: ""
  adr: ""
  pr: ""
files:
  - src/audit/models.py
  - src/audit/schemas.py
  - src/audit/service.py
  - src/audit/middleware.py
  - src/audit/router.py
  - src/audit/__init__.py
  - src/main.py
tests:
  - "uv run python TestClient script: login, POST /account, GET /audit/logs, assert POST audit row exists"
---

## Prompt

I asked Codex to implement strict mode universal audit logging with append-only persistence, mutation interception for POST/PUT/PATCH/DELETE, and a protected retrieval endpoint.

## Response snapshot

I had Codex add an `AuditLog` model, strict read schema, append-only record function, HTTP middleware that captures mutation action + actor + status code (without sensitive payloads), and `GET /audit/logs` protected by `get_current_user`.

## Outcome

- ✅ Impact: I now have universal audit logging for mutation attempts, including failed outcomes with status codes.
- 🧪 Tests: I ran a TestClient script proving `POST /account` is automatically logged and returned by `GET /audit/logs`.
- 📁 Files: I added a dedicated `src/audit` module and wired router + middleware in app startup.
- 🔁 Next prompts: I can next add role-based restriction for audit retrieval and optional correlation IDs.
- 🧠 Reflection: I kept middleware focused on safe metadata only and enforced append-only behavior by only inserting new audit rows.

## Evaluation notes (flywheel)

- Failure modes observed: None during final run.
- Graders run and results (PASS/FAIL): TestClient scenario PASS.
- Prompt variant (if applicable): v1-universal-audit
- Next experiment (smallest change to try): Add a pytest integration test file and include explicit checks for failed mutation logging.
