"""FastAPI application factory for the calculator application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.config import get_settings
from app.utils.logging import setup_logging


def create_app() -> FastAPI:
    """Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured FastAPI application instance.
    """
    # Set up logging
    setup_logging()

    # Get settings
    settings = get_settings()

    # Create FastAPI app
    app = FastAPI(
        title=settings.app_title,
        version=settings.app_version,
        description="A safe calculator API that evaluates mathematical expressions",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Mount static files
    app.mount("/static", StaticFiles(directory=settings.static_dir), name="static")

    # Include API routes
    app.include_router(router)

    # Add health check endpoint
    @app.get("/health")
    async def health_check():
        """Health check endpoint.

        Returns:
            dict: Health status.
        """
        return {"status": "healthy"}

    return app
