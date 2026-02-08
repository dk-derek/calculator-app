"""Custom exceptions for the calculator application."""


class EvaluationError(Exception):
    """Base exception for expression evaluation errors."""

    pass


class InvalidExpressionError(EvaluationError):
    """Raised when an expression has invalid syntax or structure."""

    pass


class UnsupportedOperationError(EvaluationError):
    """Raised when an unsupported operation or function is used."""

    pass


class SecurityError(EvaluationError):
    """Raised when potentially unsafe operations are attempted."""

    pass
