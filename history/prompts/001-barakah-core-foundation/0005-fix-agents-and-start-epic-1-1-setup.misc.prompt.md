---
id: 0005
title: Fix agents and start epic 1.1 setup
stage: misc
date: 2026-05-02T15:55:59+05:00
surface: codex-cli
model: gpt-5
feature: 001-barakah-core-foundation
branch: 001-barakah-core-foundation
user: waterprooffish99
command: IMPLEMENT STRICT MODE: FIX AGENTS & START EPIC 1.1
labels: [setup, fastapi, security, env, agents, strict-mode]
links:
  spec: specs/001-barakah-core-foundation/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - path: agents/shariah_scholar.md
    change: rewritten
  - path: agents/ledger_clerk.md
    change: rewritten
  - path: agents/security_chief.md
    change: rewritten
  - path: agents/api_architect.md
    change: rewritten
  - path: pyproject.toml
    change: updated dependencies
  - path: uv.lock
    change: generated
  - path: src/main.py
    change: created
  - path: src/common/settings.py
    change: created
  - path: src/__init__.py
    change: created
  - path: src/common/__init__.py
    change: created
  - path: src/auth/__init__.py
    change: created
  - path: src/user/__init__.py
    change: created
  - path: src/account/__init__.py
    change: created
  - path: src/ledger/__init__.py
    change: created
  - path: src/transaction/__init__.py
    change: created
  - path: src/compliance/__init__.py
    change: created
  - path: src/contracts/__init__.py
    change: created
  - path: src/profit/__init__.py
    change: created
  - path: src/zakat/__init__.py
    change: created
  - path: main.py
    change: replaced bootstrap entrypoint
  - path: .env.example
    change: created
  - path: .gitignore
    change: created
tests:
  - name: ruff-check
    result: PASS
    notes: `uv run ruff check .` succeeded.
---

## Prompt

I asked Codex to run strict-mode implementation for two goals: first, fix and ensure the four `agents/` persona files are actually present and aligned with the BarakahCore constitution; second, start Epic 1.1 setup by initializing a FastAPI project skeleton, installing stable dependencies via `uv add`, and configuring secure environment-variable handling with `pydantic-settings` and strong `.env` git-ignore rules.

## Response snapshot

Codex re-read the constitution, specification, plan, tasks, and all `skills/*.md` files before coding. Codex then installed stable packages using `uv add` (`fastapi`, `uvicorn`, `ruff`, `pydantic-settings`), rewrote the four agent persona files, created modular `src/` package boundaries with a basic FastAPI app and `/health` endpoint, added strict Pydantic settings loading from `.env`, added `.env.example`, and created a heavy `.gitignore` for env/secrets.

## Outcome

- ✅ Impact: I now have the requested strict-mode agent personas plus a secure baseline FastAPI scaffold aligned with API-first and Zero Trust setup requirements.
- 🧪 Tests: I ran `uv run ruff check .` and it passed.
- 📁 Files: 22 files changed/created for agents + setup skeleton + env hygiene.
- 🔁 Next prompts: Implement `T003` (Ruff config) and then proceed to `T004` database connectivity with SQLAlchemy.
- 🧠 Reflection: The most important guardrail was keeping scope tightly to setup tasks while still encoding security and strict schema boundaries early.

## Evaluation notes (flywheel)

- Failure modes observed: `uv` commands initially failed under sandbox due cache path write restrictions; resolved by rerunning with escalation.
- Graders run and results (PASS/FAIL): Ruff check PASS.
- Prompt variant (if applicable): v1-epic-1-1-bootstrap
- Next experiment (smallest change to try): Add explicit `ruff.toml` config and pre-commit hook in next step for consistent lint policy.
