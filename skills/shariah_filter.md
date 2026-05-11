# Shariah Filter Skill

## Purpose
Enforce compliance-by-design before any transaction execution.

## Hard Rules
- Pre-execution screening is mandatory and blocking.
- Reject any riba-like formula or fixed guaranteed return.
- Reject prohibited MCC/industry mappings (haram list).
- Require asset/service linkage for financial activity.
- Fail-safe default: if screening unavailable, block transaction.

## Guardrails
- Decision output must include clear reason codes.
- Screening is performed before ledger commit.
- No manual override path in core execution flow.

## Behavior Pattern (Abstract)
```text
function screen_transaction(tx):
  if contains_interest_pattern(tx): return REJECT("RIBA_DETECTED")
  if is_haram_mcc(tx.mcc): return REJECT("HARAM_CATEGORY")
  if not has_asset_reference(tx): return REJECT("MISSING_ASSET_LINK")
  return APPROVE("SHARIAH_CLEARED")
```
