# Implementation Plan: BarakahCore Foundation

**Branch**: `001-barakah-core-foundation` | **Date**: 2026-05-02 | **Spec**: [specs/001-barakah-core-foundation/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-barakah-core-foundation/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build the foundational services for BarakahCore, including Auth, User/KYC, Account, and a basic Shariah-compliant Transaction/Ledger engine. This modular monolith will establish the security, data models, and immutable double-entry standards required for a riba-free financial core.

## Technical Context

**Language/Version**: Python 3.12  
**Primary Dependencies**: FastAPI, Pydantic v2, SQLAlchemy, Alembic, python-jose (JWT)  
**Storage**: PostgreSQL (mandatory for ACID compliance)  
**Testing**: pytest, pytest-asyncio, Testcontainers (for DB integration)  
**Target Platform**: Docker-ready, Linux-based  
**Project Type**: Modular Monolith  
**Performance Goals**: Support 1000 requests per second with <200ms p95 latency  
**Constraints**: Absolute immutability for ledger entries; 1000% pre-transaction Shariah screening  
**Scale/Scope**: Initial MVP focusing on Amanah/Mudarabah accounts and Murabaha contracts

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Riba-Free Foundation**: Does this design strictly exclude interest (riba) or fixed return guarantees? (Yes, explicitly handled in Profit Engine logic)
- [x] **Asset-Backed & Ethical**: Is every transaction linked to a tangible asset/service? Is there any Haram industry exposure? (Yes, asset_reference is a core field; Haram filtering is a hard blocker)
- [x] **Risk-Sharing & Transparency**: Are contracts clear and free from excessive uncertainty (Gharar)? Does it support risk-sharing models? (Yes, Murabaha and Mudarabah are built-in)
- [x] **Auditability & Zakat**: Is the ledger entry immutable? Does the schema support Zakat eligibility identification? (Yes, LedgerEntry is append-only; Account tracks Hawl)
- [x] **Compliance by Design**: Are Shariah constraints enforced programmatically as hard blockers? (Yes, Shariah Engine is a pre-execution gatekeeper)
- [x] **Simplicity & Modularity**: Does this follow the "Simplicity First" approach (e.g., modular monolith vs microservices)? (Yes, starting as a well-structured modular monolith)

## Project Structure

### Documentation (this feature)

```text
specs/001-barakah-core-foundation/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
src/
├── auth/                # Auth & Session management
├── user/                # User & KYC management
├── account/             # Amanah & Mudarabah accounts
├── ledger/              # Immutable double-entry ledger
├── transaction/         # Shariah-cleared transfers
├── compliance/          # Shariah Engine (Gatekeeper)
├── contracts/           # Islamic Contract Engine (Murabaha)
├── profit/              # Profit calculation & distribution
├── zakat/               # Zakat tracking & calculation
├── common/              # Shared schemas, exceptions, utilities
└── main.py              # API Gateway / Entrypoint

tests/
├── integration/         # Cross-service flow tests
└── unit/                # Service-specific logic tests
```

**Structure Decision**: Modular Monolith. Namespaces are strictly separated to allow future microservices split. Internal communication uses service interfaces and Pydantic schemas.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |
