# Immutable Database Skill

## Purpose
Enforce append-only persistence for financial and audit records. Never mutate or hard-delete ledger or audit rows.

## Hard Rules
- No `UPDATE`/`DELETE` on ledger and audit tables.
- Every state change is a new event/row with timestamp and actor.
- Include deterministic references: `transaction_id`, `event_id`, `created_at`.
- Use ACID transaction boundaries for all financial writes.
- Keep reversal/correction as compensating entries, not mutation.

## Guardrails
- Reject direct balance edits; derive balances from ledger entries.
- Require immutable audit trail for both success and failure paths.
- Preserve traceability for Shariah review and Zakat readiness.

## Behavior Pattern (Abstract)
```text
function persist_financial_event(cmd):
  begin_tx()
  validate_immutability_constraints(cmd)
  insert_event_row(cmd)
  insert_related_ledger_rows(cmd)   # append only
  insert_audit_log(cmd, status="success")
  commit_tx()
```
