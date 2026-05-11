---
id: "0015"
title: "Implement strict mode ai intelligence and anomaly detection"
stage: "misc"
date: "2026-05-11"
surface: "codex-cli"
model: "gpt-5"
feature: "001-barakah-core-foundation"
branch: "001-barakah-core-foundation"
user: "local-user"
command: "manual implementation"
labels: [ai, gemini, anomaly-detection, pydantic, strict-mode]
links:
  spec: "specs/001-barakah-core-foundation/spec.md"
  ticket: ""
  adr: ""
  pr: ""
files:
  - pyproject.toml
  - uv.lock
  - src/common/settings.py
  - .env.example
  - src/ai/schemas.py
  - src/ai/service.py
  - src/ai/router.py
  - src/ai/__init__.py
  - src/main.py
tests:
  - "uv run python TestClient script: login, create accounts, execute transfers, GET /ai/insights, validate AnomalyReport"
---

## Prompt

I asked Codex to implement strict mode AI intelligence and anomaly detection with Gemini SDK setup, strict structured output parsing, fallback behavior when no API key is configured, and a protected insights endpoint.

## Response snapshot

I had Codex install `google-generativeai` via `uv add`, add `gemini_api_key` settings, implement strict `AnomalyReport` schema, implement `analyze_user_transactions` with last-10 transaction fetch and JSON-only parsing into Pydantic, and add `GET /ai/insights` behind `get_current_user`.

## Outcome

- ✅ Impact: I now have AI insights plumbing with safe fallback mode and strict typed output.
- 🧪 Tests: I ran a TestClient flow with login + multiple transfers + `/ai/insights` and validated the response with `AnomalyReport.model_validate`.
- 📁 Files: I added a new `src/ai` module, updated settings/env sample, and wired the router in the main app.
- 🔁 Next prompts: I can next migrate to the newer `google.genai` SDK and add richer anomaly prompts/heuristics.
- 🧠 Reflection: The fallback path kept local development stable with no API key and still returned valid structured output.

## Evaluation notes (flywheel)

- Failure modes observed: initial sandbox cache permission issue for `uv run`; reran with escalated permission and test passed.
- Graders run and results (PASS/FAIL): TestClient scenario PASS.
- Prompt variant (if applicable): v1-ai-anomaly
- Next experiment (smallest change to try): add a deterministic unit test for JSON extraction/parsing when Gemini returns fenced output.
