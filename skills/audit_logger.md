# Audit Logger Skill

## Purpose
Maintain universal traceability for system and financial actions.

## Hard Rules
- Log all mutation attempts, including failures.
- Include actor, action, resource, correlation ID, outcome, timestamp.
- Logs are immutable and queryable.
- Do not log secrets or full sensitive identifiers.

## Guardrails
- Attach request/transaction correlation IDs.
- Ensure audit write is part of critical flow for financial actions.
- Standardize event names for board review and compliance checks.

## Behavior Pattern (Abstract)
```text
function log_audit(event):
  safe_event = redact_sensitive_fields(event)
  append_audit_record(safe_event)
```
