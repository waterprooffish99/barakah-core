# Event Dispatcher Skill

## Purpose
Support loose coupling through domain events while keeping current modular-monolith simplicity.

## Hard Rules
- Emit domain events after successful state commit.
- Events must be versioned, timestamped, and idempotency-aware.
- Consumers must be safe for retries (at-least-once semantics mindset).
- Keep event names aligned with spec (`UserCreated`, `TransactionShariahCleared`, etc.).

## Guardrails
- Do not publish events for rolled-back transactions.
- Include correlation/causation IDs.
- Validate payload schema before dispatch.

## Behavior Pattern (Abstract)
```text
function commit_and_dispatch(result):
  begin_tx()
  persist(result)
  commit_tx()
  for evt in result.domain_events:
    dispatcher.publish(evt.name, evt.version, evt.payload)
```
