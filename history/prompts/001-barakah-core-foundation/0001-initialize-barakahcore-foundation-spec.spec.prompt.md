---
id: "0001"
title: "Initialize BarakahCore Foundation Spec"
stage: "spec"
date: "2026-05-02"
surface: "agent"
model: "Gemini"
feature: "001-barakah-core-foundation"
branch: "001-barakah-core-foundation"
user: "waterprooffish99"
command: "/sp.specify"
labels: ["spec", "foundation"]
links:
  spec: "specs/001-barakah-core-foundation/spec.md"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - specs/001-barakah-core-foundation/spec.md
  - specs/001-barakah-core-foundation/checklists/requirements.md
tests:
  - []
---

## Prompt

# 📘 BarakahCore Specification --- ## 1. System Overview BarakahCore is a backend-first financial system providing: - User & KYC management - Account management (Current/Amanah and Investment/Mudarabah) - Immutable Double-entry ledger with Zakat tracking - Transaction processing with pre-execution Shariah screening - Islamic contract execution (Murabaha first) - Basic AI insights & Explainable anomaly detection - Shariah compliance validation & hard blockers --- ## 2. Architecture ### 2.1 Initial Architecture - Modular Monolith (Strictly separated namespaces/packages) - Synchronous internal calls with strict Pydantic schema validation ### 2.2 Target Architecture - Microservices - Event-driven communication (Asynchronous) --- ## 3. Core Services --- ### 3.1 Auth Service Responsibilities: - User registration - Login authentication - Token generation (JWT) & Session Management Endpoints: - POST /signup - POST /login --- ### 3.2 User / KYC Service Responsibilities: - Store user data with strict data privacy constraints - KYC verification (mock initially) - Risk categorization Endpoints: - GET /user - POST /kyc --- ### 3.3 Account Service Responsibilities: - Create accounts (Current/Amanah vs. Investment/Mudarabah) - Maintain balances - Track Zakat eligibility periods (Hawl) - Link accounts to users Endpoints: - POST /account - GET /accounts --- ### 3.4 Ledger Service (Critical) Responsibilities: - Double-entry bookkeeping - Immutable records (Append-only, no hard deletes or silent updates) - Debit/Credit enforcement Rules: - Every transaction must have equal debit and credit - No direct balance manipulation Endpoints: - POST /ledger/entry - GET /ledger - GET /ledger/audit-trail --- ### 3.5 Transaction Service Responsibilities: - Handle transfers - Record transaction history - Interface with Shariah Compliance Engine *before* execution Endpoints: - POST /transfer (Fails if Shariah check rejects) - GET /transactions --- ### 3.6 Contract Engine (Islamic Core) Phase 1: - Murabaha (Cost-plus financing) Responsibilities: - Create tangible asset-backed contracts - Define exact cost + transparent profit structure (avoiding Gharar) Endpoints: - POST /murabaha - GET /contracts --- ### 3.7 Profit Engine Responsibilities: - Calculate actual profit margins from real economic activity - Distribute profits based on pre-agreed ratios (not fixed returns) Constraints: - Strictly no interest formulas - Profit must be outcome-based and tied to asset performance --- ### 3.8 Shariah Compliance Engine (The Gatekeeper) Responsibilities: - Pre-validate transactions as a hard system blocker - Enforce Halal industry screening Checks: - Zero interest/Riba detection - Block prohibited merchant categories/industries (Haram filtering) - Validate complete Islamic contract structure before ledger entry Endpoints: - POST /compliance/screen-transaction - GET /compliance/status --- ### 3.9 Zakat Readiness Service Responsibilities: - Track asset holding periods (Hawl) - Identify Zakat-eligible balances - Provide baseline data for end-of-year calculations Endpoints: - GET /zakat/status/{account_id} --- ### 3.10 Notification Service Responsibilities: - Send system alerts - Notify users of transactions and contract milestones --- ### 3.11 AI Service Phase 1: Rule-based & Simple LLM Responsibilities: - Spending insights - Explainable anomaly and fraud detection - Assistant for parsing Shariah rule configurations --- ### 3.12 Audit Service Responsibilities: - Maintain universal, immutable system logs - Provide full traceability for Shariah board reviews --- ## 4. Data Models --- ### User - id (UUID) - name - cnic - risk_level - kyc_status --- ### Account - id (UUID) - user_id (UUID) - account_type (Enum: AMANAH, MUDARABAH) - balance - zakat_eligible (Boolean) - hawl_start_date (Timestamp) --- ### LedgerEntry - id (UUID) - transaction_id (UUID) - debit_account (UUID) - credit_account (UUID) - amount - asset_reference (String/UUID - linking money to real asset) - timestamp --- ### Transaction - id (UUID) - from_account (UUID) - to_account (UUID) - amount - merchant_category_code (String - for Halal screening) - shariah_cleared (Boolean) --- ### Contract - id (UUID) - type (Enum: MURABAHA) - asset_description - cost_price - selling_price - profit_margin - status (Enum: DRAFT, ACTIVE, SETTLED, DEFAULTED) --- ## 5. Event System Events: - UserCreated - AccountCreated - TransactionRequested - TransactionShariahCleared / TransactionShariahRejected - TransactionSettled - ContractCreated --- ## 6. Tech Stack Backend: - Python (FastAPI for API-first design) - Pydantic (Strict data validation and schema enforcement) Database: - PostgreSQL (ACID compliance is mandatory) AI: - Gemini API Dev & Tooling: - UV package manager - Ruff (Linting/Formatting) --- ## 7. Security & Compliance - JWT authentication & Role-based access control (Zero Trust) - Strict input validation - Encrypted communication (TLS/SSL) - Data privacy compliance (GDPR/Local regulatory readiness) - Environmental variables for all sensitive keys (excluded from VC) --- ## 8. Phases --- ### Phase 1: Foundation - Auth, User, Account management - Database schemas & Pydantic models --- ### Phase 2: Core Banking & Gatekeeping - Immutable Ledger - Transactions - Shariah Compliance Engine (Basic Halal screening) --- ### Phase 3: Islamic Layer - Murabaha Contract Engine - Profit Engine - Zakat tracking integration --- ### Phase 4: Intelligence & Audit - Universal Audit Service - AI insights & Explainable Fraud rules --- ### Phase 5: Polish & Deployment - Comprehensive API Documentation - Refactoring monolith boundaries - CI/CD & GitHub readiness --- ## 9. MVP Definition MVP is complete when: - User can register and complete basic KYC - Accounts (Amanah/Mudarabah) can be created - Transfers work ONLY if cleared by Shariah Engine - Ledger is perfectly balanced and immutable - A complete Murabaha lifecycle can be executed - System gracefully blocks a non-compliant transaction --- ## 10. Future Scope (Post-MVP) - Mudarabah & Musharakah Engines - Ijara Contracts - Complete Microservices split - Kafka integration for robust Event-Driven Architecture - Advanced, specialized AI Shariah Agents"

## Response snapshot

Created the BarakahCore Foundation specification based on the project overview. Established the `001-barakah-core-foundation` branch and directory. Validated the spec against a quality checklist, ensuring it is technology-agnostic and includes necessary assumptions.

## Outcome

- ✅ Impact: High. Provides a clear roadmap for the foundational development of BarakahCore.
- 🧪 Tests: Scenarios and requirements are defined for validation.
- 📁 Files: `specs/001-barakah-core-foundation/spec.md`, `specs/001-barakah-core-foundation/checklists/requirements.md`.
- 🔁 Next prompts: `/sp.plan` to create the technical implementation plan.
- 🧠 Reflection: Translating a large architectural overview into a feature spec required careful selection of primary user journeys and functional requirements to keep the first increment manageable.

## Evaluation notes (flywheel)

- Failure modes observed: `replace` tool failure on large strings; fallback to `write_file`.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
