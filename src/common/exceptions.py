class DomainError(Exception):
    """Base class for domain-level errors."""


class LedgerImbalanceError(DomainError):
    """Raised when double-entry totals do not balance."""


class ImmutableLedgerViolation(DomainError):
    """Raised when an operation would violate append-only ledger guarantees."""


class ShariahViolationError(DomainError):
    """Raised when a payload violates Shariah compliance rules."""
