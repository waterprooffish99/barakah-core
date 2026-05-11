# Pydantic Boundaries Skill

## Purpose
Use strict schema contracts at all module and API boundaries.

## Hard Rules
- Validate all inbound/outbound payloads with Pydantic models.
- Forbid undeclared fields (`extra=forbid`).
- Use explicit enums for status/type fields.
- Convert internal domain objects to response DTOs explicitly.

## Guardrails
- No dict-shaped ad-hoc payloads across service boundaries.
- Keep validation errors deterministic and structured.
- Reuse shared value objects for money, IDs, and statuses.

## Behavior Pattern (Abstract)
```text
class TransferRequest(BaseModel):
  model_config = ConfigDict(extra="forbid")
  from_account_id: UUID
  to_account_id: UUID
  amount: Decimal
  mcc: str

function handle(req_json):
  req = TransferRequest.model_validate(req_json)
  result = service_execute(req)
  return TransferResponse.model_validate(result)
```
