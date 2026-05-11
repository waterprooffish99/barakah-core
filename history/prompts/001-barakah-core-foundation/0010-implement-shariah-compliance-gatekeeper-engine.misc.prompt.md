---
id: 0010
title: Implement shariah compliance gatekeeper engine
stage: misc
date: 2026-05-02T16:31:47+05:00
surface: codex-cli
model: gpt-5
feature: 001-barakah-core-foundation
branch: 001-barakah-core-foundation
user: waterprooffish99
command: IMPLEMENT STRICT MODE: SHARIAH COMPLIANCE ENGINE (GATEKEEPER)
labels: [shariah, compliance, gatekeeper, mcc-filter, riba-detection]
links:
  spec: specs/001-barakah-core-foundation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - path: src/common/exceptions.py
    change: updated (added ShariahViolationError)
  - path: src/compliance/engine.py
    change: created
tests:
  - name: ruff-check-src
    result: PASS
    notes: `uv run ruff check src` passed.
  - name: shariah-engine-smoke
    result: PASS
    notes: `uv run python - <<PY ...` validated valid payload pass; haram MCC and interest term payloads raise `ShariahViolationError`.
---

## Prompt

I asked Codex to implement strict-mode Shariah gatekeeping only. I required Codex to add a dedicated Shariah domain exception and build a compliance engine that blocks prohibited MCC codes and any riba-related terms in transaction payloads.

## Response snapshot

Codex added `ShariahViolationError` in shared domain exceptions and created `src/compliance/engine.py` with a `ShariahEngine` class. The engine includes a prohibited MCC list, `validate_halal_merchant(mcc)` hard-block behavior, recursive payload scanning for prohibited terms (`interest_rate`, `riba`, `apr`, `fixed_yield`), and `screen_transaction_payload` orchestration that enforces both checks.

## Outcome

- ✅ Impact: I now have a hard-blocking internal Shariah compliance gatekeeper aligned to compliance-by-design and zero-riba requirements.
- 🧪 Tests: I ran lint plus a three-case script proving valid payloads pass and prohibited payloads raise `ShariahViolationError`.
- 📁 Files: Shared exception module and compliance engine module were updated/created.
- 🔁 Next prompts: Integrate this engine into transaction orchestration before any ledger commit path.
- 🧠 Reflection: The key design choice was fail-closed recursive scanning that catches prohibited terms in both keys and nested values.

## Evaluation notes (flywheel)

- Failure modes observed: Minor implementation correction needed for a typing check in `screen_transaction_payload`; fixed immediately.
- Graders run and results (PASS/FAIL): Ruff PASS; Shariah engine smoke PASS.
- Prompt variant (if applicable): v1-shariah-gatekeeper
- Next experiment (smallest change to try): Add regression tests for nested prohibited terms and uppercase/lowercase MCC input normalization.
