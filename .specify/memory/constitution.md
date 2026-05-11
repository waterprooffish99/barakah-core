<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- List of modified principles:
  - [PRINCIPLE_1_NAME] → 2.1 Riba-Free Foundation
  - [PRINCIPLE_2_NAME] → 2.2 Asset-Backed Transactions & Ethical Screening
  - [PRINCIPLE_3_NAME] → 2.3 Risk-Sharing & Avoidance of Gharar (Uncertainty)
  - [PRINCIPLE_4_NAME] → 2.4 Transparency, Auditability, & Zakat Readiness
  - [PRINCIPLE_5_NAME] → 2.5 Event-Driven Architecture
  - [PRINCIPLE_6_NAME] → 2.6 API-First Design
  - [New] → 2.7 AI-Assisted, Human-Governed
  - [New] → 2.8 Security First (Zero Trust) & Data Privacy
  - [New] → 2.9 Modularity, Resilience, & Scalability
  - [New] → 2.10 Compliance by Design
  - [New] → 2.11 Simplicity First
- Added sections: 1. Purpose, 3. Non-Goals, 4. Success Criteria
- Removed sections: None
- Templates requiring updates:
  - .specify/templates/plan-template.md (✅ updated)
  - .specify/templates/spec-template.md (✅ reviewed, no changes needed)
  - .specify/templates/tasks-template.md (✅ reviewed, no changes needed)
- Follow-up TODOs: None
-->

# BarakahCore Constitution

## 1. Purpose

BarakahCore is a cloud-native, AI-assisted, Shariah-compliant financial core system designed to eliminate interest (riba) and replace it with transparent, asset-backed, profit-and-risk-sharing financial mechanisms.

## 2. Core Principles

### 2.1 Riba-Free Foundation
- No interest-based calculations or accruals.
- No fixed return guarantees on investment accounts.
- All earnings must be derived from real economic activity.
**Rationale**: Adherence to the fundamental prohibition of Riba in Islamic finance.

### 2.2 Asset-Backed Transactions & Ethical Screening
- Every financial activity must be linked to a tangible asset, usufruct, or service.
- Money cannot generate money independently.
- **Strict Halal Filtering:** Funds and transactions cannot be routed to or associated with prohibited (Haram) industries (e.g., alcohol, gambling, adult entertainment, conventional financial services).
**Rationale**: Ensures economic activity is real and ethically sound.

### 2.3 Risk-Sharing & Avoidance of Gharar (Uncertainty)
- Contracts must be clear, transparent, and free from excessive uncertainty (Gharar) and speculation/gambling (Maysir).
- The system must support risk-and-reward sharing architectures (e.g., Mudarabah, Musharakah) natively.
**Rationale**: Promotes fairness and transparency in financial dealings.

### 2.4 Transparency, Auditability, & Zakat Readiness
- Every transaction must be universally traceable.
- Immutable ledger system (no silent modifications or hard deletes).
- Full audit logs must be maintained for both financial and system actions.
- Ledger schemas must support the clear identification of Zakat-eligible assets and holding periods (Hawl).
**Rationale**: Ensures accountability and facilitates religious obligations.

### 2.5 Event-Driven Architecture
- System communication must rely on asynchronous events.
- Services must remain loosely coupled to prevent cascading failures.
**Rationale**: Enhances system resilience and scalability.

### 2.6 API-First Design
- All functionality is exposed via APIs.
- Frontend interfaces, AI agents, and third-party integrations consume the exact same core APIs.
**Rationale**: Enables a rich ecosystem of integrations and consistent functionality.

### 2.7 AI-Assisted, Human-Governed
- AI supports operational decisions and flags anomalies, but does not replace the Shariah compliance board.
- AI models and their outputs must be fully explainable and auditable.
**Rationale**: Leverages AI efficiency while maintaining human (Shariah) oversight.

### 2.8 Security First (Zero Trust) & Data Privacy
- Every internal and external request must be explicitly authenticated and authorized.
- No implicit trust between microservices.
- Strict adherence to data privacy, sovereignty, and regional compliance standards (e.g., GDPR, local banking regulations).
**Rationale**: Protects sensitive financial data and ensures regulatory compliance.

### 2.9 Modularity, Resilience, & Scalability
- The system must be built as modular services capable of independent deployment.
- High availability and fault tolerance are required; single points of failure must be mitigated.
**Rationale**: Ensures long-term maintainability and system uptime.

### 2.10 Compliance by Design
- Shariah constraints are enforced programmatically at the system level, acting as hard blockers against non-compliant transactions.
- Zero reliance on manual, post-transaction Shariah auditing to catch system-level violations.
**Rationale**: Automates Shariah compliance, reducing human error and risk.

### 2.11 Simplicity First
- Start as a well-structured, modular monolith to ensure rapid delivery.
- Evolve to fully distributed microservices gradually as scaling demands dictate.
**Rationale**: Avoids premature optimization and complex distributed system issues in early stages.

## 3. Non-Goals

- **No blockchain in MVP:** Focus on a centralized, highly optimized immutable ledger first.
- **No complex ML models in early phases:** Keep AI features to simple, high-impact rule sets and basic LLM assistants.
- **No scope creep:** Avoid unnecessary feature expansion beyond core financial transactions and Shariah compliance.
- **No conventional fallbacks:** The system will not contain "toggles" to behave like a conventional, interest-bearing core.

## 4. Success Criteria

- It executes 100% riba-free transactions with zero tolerance for calculation leaks.
- Cryptographic or structural ledger integrity is flawlessly maintained under high-throughput testing.
- Foundational Islamic contracts (e.g., Murabaha, Mudarabah) function, settle, and report correctly.
- All APIs are highly usable, documented, and consistently performant.
- The architectural design and transaction flows pass a formal audit by a certified Shariah compliance board.

## Governance

### Amendment Procedure
Amendments to this constitution require documentation of the proposed change, a version bump (Major/Minor/Patch), and ratification by the Shariah Compliance Board or designated project architects.

### Versioning Policy
Semantic versioning (MAJOR.MINOR.PATCH) is used:
- **MAJOR**: Backward incompatible governance or principle removals/redefinitions.
- **MINOR**: New principles or materially expanded guidance.
- **PATCH**: Clarifications, wording, typo fixes, or non-semantic refinements.

### Compliance Review
All Pull Requests and architectural designs must be verified against these core principles. Automated compliance gates must be integrated into the CI/CD pipeline where possible.

**Version**: 1.0.0 | **Ratified**: 2026-05-02 | **Last Amended**: 2026-05-02
