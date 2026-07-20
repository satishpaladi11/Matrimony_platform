"""
Database initialization.

Creates all database tables.
"""

from backend.core.logger import get_logger
from backend.database.base import Base
from backend.database.session import engine

# Import all models so SQLAlchemy registers them.
from backend.database.models import (  # noqa: F401
    Bookmark,
    Image,
    Marriage,
    Note,
    Occurrence,
    Profile,
    TelegramMessage,
)

logger = get_logger(__name__)


def create_database() -> None:
    """Create all database tables."""

    logger.info("Creating database tables...")

    Base.metadata.create_all(bind=engine)

    logger.info("Database initialized successfully.")


if __name__ == "__main__":
    create_database()