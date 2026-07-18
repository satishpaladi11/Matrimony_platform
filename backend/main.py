from fastapi import FastAPI

from backend.core.config import settings
from backend.core.constants import (
    API_V1_PREFIX,
    APP_DESCRIPTION,
    HEALTH_ENDPOINT,
)
from backend.core.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=APP_DESCRIPTION,
)


@app.get(HEALTH_ENDPOINT, tags=["Health"])
def health():
    logger.info("Health endpoint called")

    return {
        "status": "healthy",
        "application": settings.app_name,
        "version": settings.app_version,
    }


@app.get("/")
def root():
    return {
        "message": "Matrimony Profile Intelligence Platform",
        "api": API_V1_PREFIX,
    }


logger.info("Application initialized")