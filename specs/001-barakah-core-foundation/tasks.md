# Tasks: BarakahCore Foundation

**Input**: Design documents from `/specs/001-barakah-core-foundation/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize project structure with `uv` and FastAPI in root
- [x] T002 Configure environment variables and `.env` (git-ignored)
- [x] T003 [P] Configure linting and formatting with Ruff
- [x] T004 Setup SQLAlchemy connection to PostgreSQL in `src/common/database.py`
- [ ] T005 Initialize Alembic for database migrations in `alembic/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and base models

- [ ] T006 Create base model and shared utilities in `src/common/models.py`
- [x] T007 Implement password hashing utility in `src/auth/utils.py`
- [x] T008 [P] Create `LedgerEntry` DB model (Immutable) in `src/ledger/models.py`
- [x] T009 [P] Create `Transaction` DB model in `src/transaction/models.py`
- [x] T010 Implement `record_double_entry` logic in `src/ledger/service.py` (validates Debit == Credit)
- [x] T011 [P] Create `ShariahEngine` gatekeeper class in `src/compliance/engine.py`

---

## Phase 3: User Story 1 - Secure Onboarding (Priority: P1) 🎯 MVP

**Goal**: Enable user registration and KYC verification

**Independent Test**: Register a user and verify KYC status update via API

- [x] T012 [P] [US1] Create `User` DB model in `src/user/models.py`
- [x] T013 [P] [US1] Create User Pydantic schemas in `src/user/schemas.py`
- [ ] T014 [US1] Implement JWT token logic and `get_current_user` in `src/auth/service.py`
- [x] T015 [US1] Build `POST /auth/signup` and `POST /auth/login` in `src/auth/router.py`
- [ ] T016 [US1] Implement mock KYC verification logic in `src/user/service.py`
- [ ] T017 [US1] Build `GET /user` and `POST /kyc` in `src/user/router.py`

---

## Phase 4: User Story 2 - Account Management (Priority: P1)

**Goal**: Enable creation and listing of Amanah and Mudarabah accounts

**Independent Test**: Create an Amanah account and verify it appears in user's account list

- [x] T018 [P] [US2] Create `Account` DB model in `src/account/models.py`
- [x] T019 [P] [US2] Create Account Pydantic schemas in `src/account/schemas.py`
- [x] T020 [US2] Implement account service for CRUD operations in `src/account/service.py`
- [x] T021 [US2] Build `POST /accounts` and `GET /accounts` in `src/account/router.py`

---

## Phase 5: User Story 3 - Shariah-Compliant Transfers (Priority: P1)

**Goal**: Execute transfers only after Shariah clearance

**Independent Test**: Initiate transfer to Haram MCC and verify 403 Forbidden response

- [x] T022 [US3] Implement Haram MCC filtering in `src/compliance/engine.py`
- [x] T023 [US3] Implement `process_transfer` orchestration in `src/transaction/service.py`
- [x] T024 [US3] Build `POST /transactions/transfer` endpoint in `src/transaction/router.py`

---

## Phase 6: User Story 4 - Murabaha Contract Execution (Priority: P2)

**Goal**: Manage Murabaha contract lifecycle

**Independent Test**: Execute a Murabaha contract and verify ledger entries are created

- [x] T025 [P] [US4] Create `Contract` DB model (Murabaha) in `src/contracts/models.py`
- [x] T026 [US4] Implement Murabaha state machine logic in `src/contracts/service.py`
- [x] T027 [US4] Build `POST /contracts/murabaha` and execution logic in `src/contracts/router.py`

---

## Phase 7: Polish & Cross-Cutting Concerns

- [x] T028 [P] Annotate all endpoints for OpenAPI/Swagger documentation in `src/main.py`
- [x] T029 Create multi-stage `Dockerfile` using `uv`
- [x] T030 Setup `docker-compose.yml` for FastAPI and PostgreSQL
- [x] T031 Implement mutation request logging middleware for universal audit in `src/common/middleware.py`

---

## Dependencies & Execution Order

- **Phase 1 & 2** are blocking prerequisites for all User Stories.
- **US1 (Onboarding)** must complete before **US2 (Accounts)** as accounts need a user.
- **US2 (Accounts)** must complete before **US3 (Transfers)** and **US4 (Murabaha)** as they need accounts.
- **US3** and **US4** can proceed in parallel once **US2** is finished.

## Parallel Execution Examples

- T003, T008, T009 can run in parallel (different modules).
- T012 and T013 (User models/schemas) can run in parallel.
- T018 and T019 (Account models/schemas) can run in parallel.

## Implementation Strategy

1. **MVP**: Complete Phases 1-3 (Setup, Foundation, Onboarding).
2. **Incremental**: Add Accounts (Phase 4), then Transfers (Phase 5).
3. **Advanced**: Implement Murabaha Contracts (Phase 6) and Audit (Phase 7).
