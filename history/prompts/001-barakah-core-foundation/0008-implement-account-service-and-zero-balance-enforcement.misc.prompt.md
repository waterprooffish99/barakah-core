---
id: 0008
title: Implement account service and zero balance enforcement
stage: misc
date: 2026-05-02T16:20:17+05:00
surface: codex-cli
model: gpt-5
feature: 001-barakah-core-foundation
branch: 001-barakah-core-foundation
user: waterprooffish99
command: IMPLEMENT STRICT MODE: ACCOUNT SERVICE & ZERO BALANCE ENFORCEMENT
labels: [accounts, zero-balance, auth-protection, pydantic, api]
links:
  spec: specs/001-barakah-core-foundation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - path: src/account/models.py
    change: created
  - path: src/account/schemas.py
    change: created
  - path: src/account/service.py
    change: created
  - path: src/account/router.py
    change: created
  - path: src/main.py
    change: updated (account router included)
tests:
  - name: ruff-check-src
    result: PASS
    notes: `uv run ruff check src` passed.
  - name: account-flow-smoke
    result: PASS
    notes: `uv run python - <<PY ...` passed signup -> login -> POST /account -> GET /accounts; extra `balance` rejected.
---

## Prompt

I asked Codex to implement strict-mode account management foundations only, including account model/schemas, internal service logic, and protected account routes. I required Codex to enforce the critical rule that initial account balance cannot be supplied by clients and must remain zero at creation.

## Response snapshot

Codex implemented `Account` with `account_type`, `user_id` FK, `balance` defaulting to `0.0`, and `zakat_eligible`. Codex created strict schemas where `AccountCreate` only accepts `account_type`, implemented account service functions (`create_account_for_user`, `get_user_accounts`), and added protected routes (`POST /account`, `GET /accounts`) that always scope operations to `current_user.id` via `get_current_user`.

## Outcome

- ✅ Impact: I now have authenticated account creation/listing with hard zero-balance enforcement and user-level data isolation.
- 🧪 Tests: I ran lint checks and an authenticated end-to-end flow test, including a negative assertion that payloads containing `balance` are rejected.
- 📁 Files: New account domain files plus main app router wiring were added.
- 🔁 Next prompts: Implement `T016/T017` user KYC service/routes and then continue with transaction gatekeeping.
- 🧠 Reflection: The most important safeguard in this step was rejecting any client-provided initial balance and enforcing ownership by token-derived user identity.

## Evaluation notes (flywheel)

- Failure modes observed: None after implementation; route and schema behavior matched strict requirements.
- Graders run and results (PASS/FAIL): Ruff PASS; account flow PASS.
- Prompt variant (if applicable): v1-account-zero-balance
- Next experiment (smallest change to try): Add explicit DB uniqueness guard per user+account_type if product policy later requires one account type per user.
