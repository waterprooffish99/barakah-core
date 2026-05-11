# FastAPI Router Skill

## Purpose
Deliver API-first, consistent route design for modular monolith services.

## Hard Rules
- Keep router thin: validation, auth, orchestration call, response mapping.
- Business rules remain in service layer, not route handlers.
- Use dependency injection for auth/session/service access.
- Return typed response models and stable error schema.

## Guardrails
- Version API paths and keep tags coherent by domain.
- Enforce request IDs and audit hooks on mutating endpoints.
- Document endpoint contract and compliance-relevant behavior.

## Behavior Pattern (Abstract)
```text
@router.post("/transactions/transfer", response_model=TransferResponse)
function transfer(payload: TransferRequest, user=Depends(authn)):
  decision = tx_service.process_transfer(payload, actor=user.id)
  return TransferResponse.from_domain(decision)
```
