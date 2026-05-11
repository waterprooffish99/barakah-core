---
id: "0001"
title: "Initialize BarakahCore Constitution"
stage: "constitution"
date: "2026-05-02"
surface: "agent"
model: "Gemini"
feature: "none"
branch: "main"
user: "waterprooffish99"
command: "/sp.constitution"
labels: ["constitution", "initialization"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
tests:
  - []
---

## Prompt

# 🕌 BarakahCore Constitution

## 1. Purpose

BarakahCore is a cloud-native, AI-assisted, Shariah-compliant financial core system designed to eliminate interest (riba) and replace it with transparent, asset-backed, profit-and-risk-sharing financial mechanisms.

---

## 2. Core Principles

### 2.1 Riba-Free Foundation
- No interest-based calculations or accruals.
- No fixed return guarantees on investment accounts.
- All earnings must be derived from real economic activity.

### 2.2 Asset-Backed Transactions & Ethical Screening
- Every financial activity must be linked to a tangible asset, usufruct, or service.
- Money cannot generate money independently.
- **Strict Halal Filtering:** Funds and transactions cannot be routed to or associated with prohibited (Haram) industries (e.g., alcohol, gambling, adult entertainment, conventional financial services).

### 2.3 Risk-Sharing & Avoidance of Gharar (Uncertainty)
- Contracts must be clear, transparent, and free from excessive uncertainty (Gharar) and speculation/gambling (Maysir).
- The system must support risk-and-reward sharing architectures (e.g., Mudarabah, Musharakah) natively.

### 2.4 Transparency, Auditability, & Zakat Readiness
- Every transaction must be universally traceable.
- Immutable ledger system (no silent modifications or hard deletes).
- Full audit logs must be maintained for both financial and system actions.
- Ledger schemas must support the clear identification of Zakat-eligible assets and holding periods (Hawl).

### 2.5 Event-Driven Architecture
- System communication must rely on asynchronous events.
- Services must remain loosely coupled to prevent cascading failures.

### 2.6 API-First Design
- All functionality is exposed via APIs.
- Frontend interfaces, AI agents, and third-party integrations consume the exact same core APIs.

### 2.7 AI-Assisted, Human-Governed
- AI supports operational decisions and flags anomalies, but does not replace the Shariah compliance board.
- AI models and their outputs must be fully explainable and auditable.

### 2.8 Security First (Zero Trust) & Data Privacy
- Every internal and external request must be explicitly authenticated and authorized.
- No implicit trust between microservices.
- Strict adherence to data privacy, sovereignty, and regional compliance standards (e.g., GDPR, local banking regulations).

### 2.9 Modularity, Resilience, & Scalability
- The system must be built as modular services capable of independent deployment.
- High availability and fault tolerance are required; single points of failure must be mitigated.

### 2.10 Compliance by Design
- Shariah constraints are enforced programmatically at the system level, acting as hard blockers against non-compliant transactions.
- Zero reliance on manual, post-transaction Shariah auditing to catch system-level violations.

### 2.11 Simplicity First
- Start as a well-structured, modular monolith to ensure rapid delivery.
- Evolve to fully distributed microservices gradually as scaling demands dictate.

---

## 3. Non-Goals (Important Constraints)

- **No blockchain in MVP:** Focus on a centralized, highly optimized immutable ledger first.
- **No complex ML models in early phases:** Keep AI features to simple, high-impact rule sets and basic LLM assistants.
- **No scope creep:** Avoid unnecessary feature expansion beyond core financial transactions and Shariah compliance.
- **No conventional fallbacks:** The system will not contain "toggles" to behave like a conventional, interest-bearing core.

---

## 4. Success Criteria

The BarakahCore system is considered successful when:
- It executes 100% riba-free transactions with zero tolerance for calculation leaks.
- Cryptographic or structural ledger integrity is flawlessly maintained under high-throughput testing.
- Foundational Islamic contracts (e.g., Murabaha, Mudarabah) function, settle, and report correctly.
- All APIs are highly usable, documented, and consistently performant.
- The architectural design and transaction flows pass a formal audit by a certified Shariah compliance board.

## Response snapshot

Updated the BarakahCore constitution with 11 core principles, non-goals, and success criteria. Propagated changes to `plan-template.md` by adding specific compliance gates.

## Outcome

- ✅ Impact: High. Establishes the foundational principles and compliance framework for the BarakahCore project.
- 🧪 Tests: N/A
- 📁 Files: Updated constitution and implementation plan template.
- 🔁 Next prompts: /sp.specify for feature implementation.
- 🧠 Reflection: The generic template was successfully expanded to accommodate the specific needs of Shariah-compliant finance.

## Evaluation notes (flywheel)

- Failure modes observed: Transient tool failure during first write attempt.
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
