---
id: "0013"
title: "Implement strict mode zakat readiness and hawl tracking"
stage: "misc"
date: "2026-05-11"
surface: "codex-cli"
model: "gpt-5"
feature: "001-barakah-core-foundation"
branch: "001-barakah-core-foundation"
user: "local-user"
command: "manual implementation"
labels: [zakat, hawl, shariah, api, strict-mode]
links:
  spec: "specs/001-barakah-core-foundation/spec.md"
  ticket: ""
  adr: ""
  pr: ""
files:
  - src/account/models.py
  - src/account/service.py
  - src/zakat/schemas.py
  - src/zakat/service.py
  - src/zakat/router.py
  - src/zakat/__init__.py
  - src/main.py
tests:
  - "uv run python TestClient script for 355-day hawl and 1000.00 balance => 25.00 zakat"
---

## Prompt

I asked Codex to implement Epic 3.2 strict mode for Zakat readiness and Hawl tracking, including `hawl_start_date` persistence, strict Zakat status schema, a protected `GET /zakat/status/{account_id}` endpoint, and exact 2.5% liability logic after 354 lunar days when Nisab is met.

## Response snapshot

I had Codex add `hawl_start_date` to the `Account` model, initialize it at account creation for Zakat-eligible accounts, implement `calculate_zakat_status(account)` with Nisab threshold `500.00`, lunar hawl `354`, and liability formula `current_balance * 0.025`, and expose `GET /zakat/status/{account_id}` with ownership checks via `get_current_user`.

## Outcome

- ✅ Impact: I now have strict Zakat/Hawl API flow implemented end-to-end for MVP.
- 🧪 Tests: I ran a TestClient script that creates a MUDARABAH account, manually sets `hawl_start_date` to 355 days ago and `balance` to `1000.00`, and verifies `zakat_liability_amount == 25.00`.
- 📁 Files: I updated account model/service, added zakat schemas/service/router package, and wired zakat router in main app.
- 🔁 Next prompts: I can next add formal pytest coverage and optionally mark checklist items in `tasks.md`.
- 🧠 Reflection: I had one SQLite timezone edge case (naive vs aware datetime), and Codex fixed it by normalizing naive dates to UTC before day calculations.

## Evaluation notes (flywheel)

- Failure modes observed: Initial UUID string query mismatch in test script; timezone arithmetic issue due to SQLite returning naive datetimes.
- Graders run and results (PASS/FAIL): TestClient scenario PASS.
- Prompt variant (if applicable): v1-zakat-hawl-strict
- Next experiment (smallest change to try): Add a dedicated `tests/integration/test_zakat_status.py` file and run it in CI.
