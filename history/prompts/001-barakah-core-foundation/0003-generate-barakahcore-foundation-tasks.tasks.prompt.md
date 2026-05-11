---
id: "0003"
title: "Generate BarakahCore Foundation Tasks"
stage: "tasks"
date: "2026-05-02"
surface: "agent"
model: "Gemini"
feature: "001-barakah-core-foundation"
branch: "001-barakah-core-foundation"
user: "waterprooffish99"
command: "/sp.tasks"
labels: ["tasks", "implementation", "foundation"]
links:
  spec: "specs/001-barakah-core-foundation/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - specs/001-barakah-core-foundation/tasks.md
tests:
  - []
---

## Prompt

# 📋 Agent Task Execution Backlog *Instructions for Agents: Execute strictly one task at a time. Ensure Pydantic schemas, database models, and route logic are completely tested before marking a task complete. Do not alter configurations unless explicitly instructed.* --- ## Phase 1: Foundation ### Epic 1.1: Project Setup & Config - [ ] **Task 1.1.1:** Initialize the project using the `uv` package manager. Setup FastAPI, Uvicorn, and Ruff for linting. - [ ] **Task 1.1.2:** Configure environment variables handling (ensure `.env` is git-ignored for security). - [ ] **Task 1.1.3:** Setup SQLAlchemy/SQLModel connection to PostgreSQL. Create base database session dependencies. ### Epic 1.2: User & Auth Services - [ ] **Task 1.2.1:** Create `User` Pydantic schemas (Create, Read, Update) and the corresponding Database Model (UUID, Name, CNIC, Risk Level). - [ ] **Task 1.2.2:** Implement password hashing utility and JWT token generation/validation logic. - [ ] **Task 1.2.3:** Build `/signup` and `/login` endpoints in the Auth router. - [ ] **Task 1.2.4:** Implement `get_current_user` dependency for route protection. ### Epic 1.3: Account Service - [ ] **Task 1.3.1:** Create `Account` Pydantic schemas and DB Model (UUID, UserID, Type [Amanah/Mudarabah], Balance, Zakat Eligible). - [ ] **Task 1.3.2:** Implement internal service functions for account creation and balance retrieval. - [ ] **Task 1.3.3:** Build protected API endpoints: `POST /account` and `GET /accounts`. --- ## Phase 2: Core Banking & Gatekeeping ### Epic 2.1: The Immutable Ledger - [ ] **Task 2.1.1:** Create `LedgerEntry` schemas and DB Model. Ensure no `update` or `delete` methods are exposed in the repository layer. - [ ] **Task 2.1.2:** Implement `record_double_entry` internal function. It MUST validate that Debit == Credit before committing to the database. ### Epic 2.2: Shariah Compliance Engine (Gatekeeper) - [ ] **Task 2.2.1:** Create a `ShariahEngine` class with a `validate_transaction` method. - [ ] **Task 2.2.2:** Implement hardcoded rules blocking specific Merchant Category Codes (MCCs) representing Haram industries. - [ ] **Task 2.2.3:** Implement rule to explicitly reject any transaction payload containing an "interest_rate" or "riba" parameter. ### Epic 2.3: Transaction Service - [ ] **Task 2.3.1:** Create `Transaction` schemas and DB Model (Tracking from/to, amount, MCC, shariah_cleared boolean). - [ ] **Task 2.3.2:** Implement `process_transfer` logic. **Flow:** 1. Pass to Shariah Engine -> 2. If cleared, pass to Ledger Service -> 3. Record Transaction. - [ ] **Task 2.3.3:** Build `POST /transfer` endpoint. Map Shariah rejections to 403 Forbidden HTTP responses with clear explanations. --- ## Phase 3: Islamic Layer ### Epic 3.1: Murabaha Contract Engine - [ ] **Task 3.1.1:** Create `Contract` schemas and DB Model (Type, Asset Desc, Cost Price, Selling Price, Profit Margin, Status). - [ ] **Task 3.1.2:** Implement Murabaha state machine (Draft -> Active -> Settled). - [ ] **Task 3.1.3:** Build logic to automatically calculate total `selling_price` based on cost and pre-agreed profit margin. - [ ] **Task 3.1.4:** Build endpoints: `POST /murabaha` (Draft creation) and `POST /murabaha/{id}/execute` (Triggers ledger entries). ### Epic 3.2: Zakat Readiness - [ ] **Task 3.2.1:** Add `hawl_start_date` tracking logic to Account Service. - [ ] **Task 3.2.2:** Build `GET /zakat/status/{account_id}` endpoint to calculate days held and identify if balance meets Nisab (mock threshold for MVP). --- ## Phase 4: Intelligence & Audit ### Epic 4.1: Universal Audit - [ ] **Task 4.1.1:** Implement a FastAPI middleware or decorator that logs every incoming mutation request (POST/PUT/PATCH) and its executor to an append-only `AuditLog` table. ### Epic 4.2: AI Service - [ ] **Task 4.2.1:** Integrate Gemini API SDK into the project safely using environment variables. - [ ] **Task 4.2.2:** Build an internal function that feeds daily transaction summaries to the AI to flag potential structuring (structuring deposits to avoid limits) or anomaly patterns, outputting a JSON risk score. --- ## Phase 5: Polish & Deployment ### Epic 5.1: Finalization - [ ] **Task 5.1.1:** Review and annotate all endpoints for robust Swagger/OpenAPI documentation. - [ ] **Task 5.1.2:** Write a multi-stage `Dockerfile` suitable for production (using `uv` for fast builds). - [ ] **Task 5.1.3:** Set up a basic `docker-compose.yml` that spins up the FastAPI app and PostgreSQL database together.

## Response snapshot

Generated 31 actionable, dependency-ordered tasks for the BarakahCore Foundation. The tasks are organized into 7 phases, starting from project setup to production readiness, with a clear focus on user story priority and foundational prerequisites.

## Outcome

- ✅ Impact: High. Provides a clear, executable backlog for implementation.
- 🧪 Tests: Independent test criteria defined for each user story phase.
- 📁 Files: specs/001-barakah-core-foundation/tasks.md.
- 🔁 Next prompts: /sp.implement to begin implementation.
- 🧠 Reflection: The task breakdown ensures that critical Shariah and Ledger components are built early as foundations, while keeping user stories independently deliverable.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
