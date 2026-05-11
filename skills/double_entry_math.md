# Double-Entry Math Skill

## Purpose
Guarantee balanced accounting for every financial movement.

## Hard Rules
- Total debits must equal total credits for each posting set.
- Amounts must be positive and precision-safe (fixed decimal).
- Multi-leg transactions must validate aggregate equality.
- No posting without explicit account IDs and asset reference.

## Guardrails
- Reject zero/negative or precision-invalid amounts.
- Block commit when `sum(debits) != sum(credits)`.
- Record balancing validation result in audit metadata.

## Behavior Pattern (Abstract)
```text
function post_entries(lines):
  debit_total = sum(line.amount for line in lines if line.side == DEBIT)
  credit_total = sum(line.amount for line in lines if line.side == CREDIT)
  if debit_total != credit_total:
    raise LedgerImbalanceError
  append_all(lines)
```
