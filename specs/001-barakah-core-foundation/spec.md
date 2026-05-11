# Feature Specification: BarakahCore Foundation

**Feature Branch**: `001-barakah-core-foundation`  
**Created**: 2026-05-02  
**Status**: Draft  
**Input**: User description: "# 📘 BarakahCore Specification --- ## 1. System Overview BarakahCore is a backend-first financial system providing: - User & KYC management - Account management (Current/Amanah and Investment/Mudarabah) - Immutable Double-entry ledger with Zakat tracking - Transaction processing with pre-execution Shariah screening - Islamic contract execution (Murabaha first) - Basic AI insights & Explainable anomaly detection - Shariah compliance validation & hard blockers --- ## 2. Architecture ### 2.1 Initial Architecture - Modular Monolith (Strictly separated namespaces/packages) - Synchronous internal calls with strict Pydantic schema validation ### 2.2 Target Architecture - Microservices - Event-driven communication (Asynchronous) --- ## 3. Core Services --- ### 3.1 Auth Service Responsibilities: - User registration - Login authentication - Token generation (JWT) & Session Management Endpoints: - POST /signup - POST /login --- ### 3.2 User / KYC Service Responsibilities: - Store user data with strict data privacy constraints - KYC verification (mock initially) - Risk categorization Endpoints: - GET /user - POST /kyc --- ### 3.3 Account Service Responsibilities: - Create accounts (Current/Amanah vs. Investment/Mudarabah) - Maintain balances - Track Zakat eligibility periods (Hawl) - Link accounts to users Endpoints: - POST /account - GET /accounts --- ### 3.4 Ledger Service (Critical) Responsibilities: - Double-entry bookkeeping - Immutable records (Append-only, no hard deletes or silent updates) - Debit/Credit enforcement Rules: - Every transaction must have equal debit and credit - No direct balance manipulation Endpoints: - POST /ledger/entry - GET /ledger - GET /ledger/audit-trail --- ### 3.5 Transaction Service Responsibilities: - Handle transfers - Record transaction history - Interface with Shariah Compliance Engine *before* execution Endpoints: - POST /transfer (Fails if Shariah check rejects) - GET /transactions --- ### 3.6 Contract Engine (Islamic Core) Phase 1: - Murabaha (Cost-plus financing) Responsibilities: - Create tangible asset-backed contracts - Define exact cost + transparent profit structure (avoiding Gharar) Endpoints: - POST /murabaha - GET /contracts --- ### 3.7 Profit Engine Responsibilities: - Calculate actual profit margins from real economic activity - Distribute profits based on pre-agreed ratios (not fixed returns) Constraints: - Strictly no interest formulas - Profit must be outcome-based and tied to asset performance --- ### 3.8 Shariah Compliance Engine (The Gatekeeper) Responsibilities: - Pre-validate transactions as a hard system blocker - Enforce Halal industry screening Checks: - Zero interest/Riba detection - Block prohibited merchant categories/industries (Haram filtering) - Validate complete Islamic contract structure before ledger entry Endpoints: - POST /compliance/screen-transaction - GET /compliance/status --- ### 3.9 Zakat Readiness Service Responsibilities: - Track asset holding periods (Hawl) - Identify Zakat-eligible balances - Provide baseline data for end-of-year calculations Endpoints: - GET /zakat/status/{account_id} --- ### 3.10 Notification Service Responsibilities: - Send system alerts - Notify users of transactions and contract milestones --- ### 3.11 AI Service Phase 1: Rule-based & Simple LLM Responsibilities: - Spending insights - Explainable anomaly and fraud detection - Assistant for parsing Shariah rule configurations --- ### 3.12 Audit Service Responsibilities: - Maintain universal, immutable system logs - Provide full traceability for Shariah board reviews --- ## 4. Data Models --- ### User - id (UUID) - name - cnic - risk_level - kyc_status --- ### Account - id (UUID) - user_id (UUID) - account_type (Enum: AMANAH, MUDARABAH) - balance - zakat_eligible (Boolean) - hawl_start_date (Timestamp) --- ### LedgerEntry - id (UUID) - transaction_id (UUID) - debit_account (UUID) - credit_account (UUID) - amount - asset_reference (String/UUID - linking money to real asset) - timestamp --- ### Transaction - id (UUID) - from_account (UUID) - to_account (UUID) - amount - merchant_category_code (String - for Halal screening) - shariah_cleared (Boolean) --- ### Contract - id (UUID) - type (Enum: MURABAHA) - asset_description - cost_price - selling_price - profit_margin - status (Enum: DRAFT, ACTIVE, SETTLED, DEFAULTED) --- ## 5. Event System Events: - UserCreated - AccountCreated - TransactionRequested - TransactionShariahCleared / TransactionShariahRejected - TransactionSettled - ContractCreated --- ## 6. Tech Stack Backend: - Python (FastAPI for API-first design) - Pydantic (Strict data validation and schema enforcement) Database: - PostgreSQL (ACID compliance is mandatory) AI: - Gemini API Dev & Tooling: - UV package manager - Ruff (Linting/Formatting) --- ## 7. Security & Compliance - JWT authentication & Role-based access control (Zero Trust) - Strict input validation - Encrypted communication (TLS/SSL) - Data privacy compliance (GDPR/Local regulatory readiness) - Environmental variables for all sensitive keys (excluded from VC) --- ## 8. Phases --- ### Phase 1: Foundation - Auth, User, Account management - Database schemas & Pydantic models --- ### Phase 2: Core Banking & Gatekeeping - Immutable Ledger - Transactions - Shariah Compliance Engine (Basic Halal screening) --- ### Phase 3: Islamic Layer - Murabaha Contract Engine - Profit Engine - Zakat tracking integration --- ### Phase 4: Intelligence & Audit - Universal Audit Service - AI insights & Explainable Fraud rules --- ### Phase 5: Polish & Deployment - Comprehensive API Documentation - Refactoring monolith boundaries - CI/CD & GitHub readiness --- ## 9. MVP Definition MVP is complete when: - User can register and complete basic KYC - Accounts (Amanah/Mudarabah) can be created - Transfers work ONLY if cleared by Shariah Engine - Ledger is perfectly balanced and immutable - A complete Murabaha lifecycle can be executed - System gracefully blocks a non-compliant transaction --- ## 10. Future Scope (Post-MVP) - Mudarabah & Musharakah Engines - Ijara Contracts - Complete Microservices split - Kafka integration for robust Event-Driven Architecture - Advanced, specialized AI Shariah Agents"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Secure Onboarding (Priority: P1)

Users can register and complete KYC to start using the financial core.

**Why this priority**: Essential first step for any user interaction and regulatory compliance.

**Independent Test**: Register a new user and verify their KYC status can be updated and checked.

**Acceptance Scenarios**:

1. **Given** a new user, **When** they provide valid registration details, **Then** an account is created with "PENDING" KYC status.
2. **Given** a registered user, **When** they complete the KYC process, **Then** their status is updated to "VERIFIED".

---

### User Story 2 - Account Management (Priority: P1)

Verified users can create Amanah (Current) and Mudarabah (Investment) accounts.

**Why this priority**: Core functionality of the banking system enabling fund storage and investment.

**Independent Test**: Create both account types and verify they appear correctly in the user's account list.

**Acceptance Scenarios**:

1. **Given** a verified user, **When** they request an Amanah account, **Then** a new account is created and linked to them.
2. **Given** a verified user, **When** they request a Mudarabah account, **Then** a new account is created with Zakat tracking enabled.

---

### User Story 3 - Shariah-Compliant Transfers (Priority: P1)

Users can transfer funds, which are only executed if they pass Shariah screening.

**Why this priority**: Core value proposition ensuring all financial activities are Halal.

**Independent Test**: Perform transfers to both compliant and non-compliant merchants and verify outcomes.

**Acceptance Scenarios**:

1. **Given** a user with sufficient balance, **When** they transfer to a Halal merchant, **Then** the transaction is cleared and the ledger is updated.
2. **Given** a user with sufficient balance, **When** they transfer to a Haram merchant, **Then** the system blocks the transaction and logs a compliance violation.

---

### User Story 4 - Murabaha Contract Execution (Priority: P2)

Users can enter into a Murabaha contract for asset-backed financing.

**Why this priority**: Implements the first foundational Islamic contract type.

**Independent Test**: Execute a full Murabaha lifecycle from draft to settlement.

**Acceptance Scenarios**:

1. **Given** a verified user, **When** a Murabaha contract is created for an asset, **Then** the cost and profit margin are explicitly documented.
2. **Given** an active Murabaha contract, **When** the user completes payments, **Then** the status is updated to "SETTLED".

### Edge Cases

- **Insufficient Balance**: System must gracefully reject transfers exceeding available funds.
- **KYC Failure**: System must restrict financial activities for users who fail KYC.
- **Concurrent Ledger Entries**: System must ensure ACID compliance to prevent race conditions in balancing debits/credits.
- **Shariah Engine Timeout**: System must fail-safe (block) if screening cannot be completed.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide secure user registration, authentication, and session management.
- **FR-002**: System MUST support KYC verification with risk categorization.
- **FR-003**: System MUST allow creation of Amanah and Mudarabah accounts.
- **FR-004**: System MUST maintain an immutable, double-entry ledger for all financial movements.
- **FR-005**: System MUST enforce Shariah screening on all transactions prior to execution.
- **FR-006**: System MUST block transactions to prohibited (Haram) merchant categories (e.g., gambling, alcohol).
- **FR-007**: System MUST track Zakat eligibility periods (Hawl) for Mudarabah accounts.
- **FR-008**: System MUST support the execution of Murabaha (cost-plus) contracts.
- **FR-009**: System MUST calculate and distribute profits based on actual asset performance, not fixed rates.
- **FR-010**: System MUST maintain immutable logs for all system and financial actions (Universal Audit).

### Assumptions & Dependencies

- **KYC Integration**: For Phase 1, KYC verification is assumed to be a mock or simplified internal process.
- **Merchant Data**: Merchant category codes (MCC) are assumed to be available and accurate for all transactions.
- **Data Privacy**: The system assumes adherence to standard financial data privacy regulations (e.g., GDPR).
- **External Feeds**: Asset performance data for profit calculations is assumed to be provided by an external, reliable source.

### Key Entities *(include if feature involves data)*

- **User**: Represents a client; tracks KYC status, CNIC, and risk level.
- **Account**: Represents a financial bucket (Amanah or Mudarabah); tracks balance and Zakat metadata.
- **LedgerEntry**: Immutable record of a debit/credit pair; linked to a transaction and asset reference.
- **Transaction**: Represents a movement of funds; tracks Shariah clearance status and merchant category code.
- **Contract**: Represents an Islamic financial agreement (e.g., Murabaha); tracks asset description, cost, and profit margin.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can complete registration and KYC in under 5 minutes.
- **SC-002**: 100% of transactions undergo Shariah screening before ledger commitment.
- **SC-003**: System blocks 100% of transactions flagged by the Haram filtering engine.
- **SC-004**: Ledger remains perfectly balanced (debits = credits) at all times.
- **SC-005**: Murabaha contracts are executed with zero interest-based calculations.
- **SC-006**: Audit trail provides 100% traceability for Shariah board reviews.
