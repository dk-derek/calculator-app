"""API route handlers for the calculator application."""

import logging
from typing import Union

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.config import get_settings
from app.core.evaluator import SafeCalculator
from app.core.exceptions import EvaluationError
from app.models.schemas import CalcErrorResponse, CalcRequest, CalcSuccessResponse

# Set up logger
logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

# Create calculator instance
calculator = SafeCalculator()

# Get settings
settings = get_settings()


@router.post(
    "/api/calc",
    response_model=Union[CalcSuccessResponse, CalcErrorResponse],
    responses={
        200: {"model": CalcSuccessResponse, "description": "Calculation successful"},
        400: {"model": CalcErrorResponse, "description": "Invalid expression"},
    },
)
async def calculate(request: CalcRequest) -> Union[CalcSuccessResponse, CalcErrorResponse]:
    """Calculate the result of a mathematical expression.

    Args:
        request: The calculation request containing the expression.

    Returns:
        Union[CalcSuccessResponse, CalcErrorResponse]: The calculation result or error.

    Examples:
        Request: {"expr": "2 + 2"}
        Response: {"result": 4}

        Request: {"expr": "sin(pi/2)"}
        Response: {"result": 1.0}

        Request: {"expr": "invalid"}
        Response: {"error": "Invalid syntax: ..."}
    """
    expr = request.expr
    logger.info(f"Calculating expression: {expr}")

    try:
        result = calculator.evaluate(expr)
        logger.info(f"Result: {result}")
        return CalcSuccessResponse(result=result)

    except EvaluationError as e:
        logger.warning(f"Evaluation error for '{expr}': {e}")
        return CalcErrorResponse(error=str(e))

    except ZeroDivisionError as e:
        logger.warning(f"Division by zero in '{expr}': {e}")
        return CalcErrorResponse(error=str(e))

    except Exception as e:
        logger.error(f"Unexpected error evaluating '{expr}': {e}", exc_info=True)
        return CalcErrorResponse(error=f"Unexpected error: {e}")


@router.get("/")
async def index() -> FileResponse:
    """Serve the calculator UI.

    Returns:
        FileResponse: The main HTML file.
    """
    return FileResponse(f"{settings.static_dir}/index.html")
