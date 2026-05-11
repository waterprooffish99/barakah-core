# Error Handling Skill

## Purpose
Use predictable, compliance-safe failures across domains.

## Hard Rules
- Prefer typed domain exceptions with machine-readable codes.
- Never leak secrets or internals in client-facing errors.
- Compliance failures return explicit blocker reason.
- On uncertain external checks (e.g., screening timeout), fail closed.

## Guardrails
- Map domain errors to consistent HTTP responses.
- Emit audit event on each blocked or failed mutation.
- Keep error schema stable: `code`, `message`, `details`, `correlation_id`.

## Behavior Pattern (Abstract)
```text
try:
  execute_command(cmd)
except ShariahViolation as e:
  log_audit(block_event(e))
  return http_403(code=e.code, details=e.meta)
except ValidationError as e:
  return http_422(code="VALIDATION_ERROR")
except Exception:
  return http_500(code="INTERNAL_ERROR")
```
