"""Logging configuration for the calculator application."""

import logging
import sys
from typing import Any, Dict

from app.config import get_settings


def setup_logging() -> None:
    """Configure application logging.

    Sets up structured logging with appropriate format and level
    based on application settings.
    """
    settings = get_settings()

    # Configure logging format
    log_format = (
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        if not settings.debug
        else "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
    )

    # Configure root logger
    logging.basicConfig(
        level=getattr(logging, settings.log_level.upper(), logging.INFO),
        format=log_format,
        handlers=[logging.StreamHandler(sys.stdout)],
    )

    # Set uvicorn log level
    logging.getLogger("uvicorn").setLevel(
        getattr(logging, settings.log_level.upper(), logging.INFO)
    )
    logging.getLogger("uvicorn.access").setLevel(
        getattr(logging, settings.log_level.upper(), logging.INFO)
    )


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance.

    Args:
        name: The name of the logger (typically __name__).

    Returns:
        logging.Logger: Configured logger instance.
    """
    return logging.getLogger(name)
