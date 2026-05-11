---
id: 0012
title: Implement murabaha contract engine
stage: misc
date: 2026-05-02T16:59:11+05:00
surface: codex-cli
model: gpt-5
feature: 001-barakah-core-foundation
branch: 001-barakah-core-foundation
user: waterprooffish99
command: IMPLEMENT STRICT MODE: MURABAHA CONTRACT ENGINE
labels: [murabaha, contracts, state-machine, shariah, api]
links:
  spec: specs/001-barakah-core-foundation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - path: src/contracts/models.py
    change: created
  - path: src/contracts/schemas.py
    change: created
  - path: src/contracts/service.py
    change: created
  - path: src/contracts/router.py
    change: created
  - path: src/main.py
    change: updated (contracts router included)
tests:
  - name: ruff-check-src
    result: PASS
    notes: `uv run ruff check src` passed.
  - name: murabaha-lifecycle-smoke
    result: PASS
    notes: `uv run python - <<PY ...` validated DRAFT creation, backend selling_price calculation, and execute to ACTIVE.
---

## Prompt

I asked Codex to implement strict-mode Murabaha contract foundations only, including the contract model and schemas, internal lifecycle service methods, and protected API endpoints for draft creation and execution.

## Response snapshot

Codex implemented the `Contract` model with Murabaha-specific fields and status enum, created strict schemas where `ContractCreate` only accepts `asset_description`, `cost_price`, and `profit_margin`, implemented `create_draft_murabaha` with backend-only `selling_price = cost_price + profit_margin`, implemented `execute_murabaha` as `DRAFT -> ACTIVE`, and exposed protected endpoints `POST /murabaha` and `POST /murabaha/{contract_id}/execute`.

## Outcome

- ✅ Impact: I now have a Shariah-aligned Murabaha contract engine with strict cost-plus computation and controlled lifecycle transitions.
- 🧪 Tests: I ran lint and an authenticated end-to-end Murabaha lifecycle smoke test.
- 📁 Files: Contracts domain model, schemas, service, router, and app wiring were added/updated.
- 🔁 Next prompts: Add settlement/default transitions and contract list retrieval endpoints.
- 🧠 Reflection: The key compliance control is that `selling_price` is computed server-side and cannot be supplied by clients.

## Evaluation notes (flywheel)

- Failure modes observed: None in this implementation step after integration.
- Graders run and results (PASS/FAIL): Ruff PASS; Murabaha lifecycle PASS.
- Prompt variant (if applicable): v1-murabaha-engine
- Next experiment (smallest change to try): Add explicit negative tests for execute on non-DRAFT contracts.
