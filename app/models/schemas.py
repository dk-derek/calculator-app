"""Pydantic models for request and response validation."""

from typing import Union

from pydantic import BaseModel, Field, field_validator


class CalcRequest(BaseModel):
    """Request model for calculator endpoint."""

    expr: str = Field(..., description="Mathematical expression to evaluate")

    @field_validator("expr")
    @classmethod
    def validate_expr(cls, v: str) -> str:
        """Validate and sanitize the expression.

        Args:
            v: The expression string.

        Returns:
            str: The sanitized expression.

        Raises:
            ValueError: If expression is empty or too long.
        """
        # Strip whitespace
        v = v.strip()

        # Check if empty
        if not v:
            raise ValueError("Expression cannot be empty")

        # Limit expression length to prevent abuse
        max_length = 1000
        if len(v) > max_length:
            raise ValueError(f"Expression too long (max {max_length} characters)")

        return v


class CalcSuccessResponse(BaseModel):
    """Success response model for calculator endpoint."""

    result: Union[int, float] = Field(..., description="Calculated result")


class CalcErrorResponse(BaseModel):
    """Error response model for calculator endpoint."""

    error: str = Field(..., description="Error message")
