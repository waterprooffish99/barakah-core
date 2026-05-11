# Research: BarakahCore Foundation

## 1. Tech Stack: Python 3.12 & FastAPI

- **Decision**: Python 3.12 + FastAPI with Pydantic v2.
- **Rationale**: Python 3.12 offers significant performance improvements and better type hinting. FastAPI provides high-performance async support and native OpenAPI generation. Pydantic v2 is drastically faster for data validation, which is critical for financial transactions.
- **Alternatives Considered**: Go (rejected for faster development speed in Python and better ecosystem for Shariah/AI rule-sets), Node.js (rejected for better type safety and financial ecosystem in Python).

## 2. Immutable Double-Entry Ledger in PostgreSQL

- **Decision**: Append-only ledger table with triggers or application-level locks to prevent updates/deletes.
- **Rationale**: Immutability is a core Shariah requirement for auditability. A double-entry system ensures debits and credits always balance. PostgreSQL's ACID compliance is non-negotiable for ledger integrity.
- **Alternatives Considered**: Event Sourcing (considered for long-term but complex for MVP; modular monolith with strict ledger service is simpler for Phase 1).

## 3. Shariah-Compliant Profit Distribution

- **Decision**: Profit-and-Loss Sharing (PLS) based on pre-agreed ratios of *actual* realized profit.
- **Rationale**: Fixed returns are riba. Profit must be derived from real economic activity.
- **Alternatives Considered**: Fixed interest rates (Strictly prohibited by Constitution).

## 4. Zero-Trust Security (JWT)

- **Decision**: Short-lived JWTs for session management with asymmetric signing (RS256).
- **Rationale**: Ensures that every request between modules (and eventually services) is explicitly authenticated and authorized.
- **Alternatives Considered**: Simple API keys (less secure for complex service mesh), OAuth2 (too heavy for initial internal monolith communication).

## 5. Shariah Engine (Halal Screening)

- **Decision**: Rule-based engine checking Merchant Category Codes (MCC) and Shariah-prohibited lists.
- **Rationale**: Provides immediate, programmatic blocking of non-compliant transactions.
- **Alternatives Considered**: Manual audit (too slow, violates "Compliance by Design").
