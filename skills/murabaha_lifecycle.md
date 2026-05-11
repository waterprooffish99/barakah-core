# Murabaha Lifecycle Skill

## Purpose
Implement transparent, asset-backed Murabaha flow without interest.

## Hard Rules
- Must store cost price, selling price, and explicit profit margin.
- Asset description/reference is mandatory.
- Contract states are explicit: `DRAFT -> ACTIVE -> SETTLED | DEFAULTED`.
- No interest accrual or time-value interest formula.

## Guardrails
- Validate `selling_price = cost_price + profit_margin`.
- Prevent invalid state transitions.
- Log contract milestones in immutable audit trail.

## Behavior Pattern (Abstract)
```text
function create_murabaha(cmd):
  assert cmd.asset_reference
  assert cmd.selling_price == cmd.cost_price + cmd.profit_margin
  contract = new_contract(state=DRAFT, ...)
  append_contract_event(contract, "CREATED")
  return contract
```
