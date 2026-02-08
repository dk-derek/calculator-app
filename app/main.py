"""Application entry point for the calculator application."""

from app import create_app
from app.config import get_settings

# Create the FastAPI application
app = create_app()

if __name__ == "__main__":
    import uvicorn

    # Get settings
    settings = get_settings()

    # Run the application
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )
