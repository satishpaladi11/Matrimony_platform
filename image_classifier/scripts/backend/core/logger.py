from pathlib import Path
import sys

from loguru import logger

from backend.core.config import settings


# ---------------------------------------------------------
# Create log directory if it doesn't exist
# ---------------------------------------------------------
Path(settings.log_dir).mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------
# Remove default Loguru handler
# ---------------------------------------------------------
logger.remove()

# ---------------------------------------------------------
# Console Logger
# ---------------------------------------------------------
logger.add(
    sys.stdout,
    level=settings.log_level,
    colorize=True,
    enqueue=True,
    backtrace=False,
    diagnose=False,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    ),
)

# ---------------------------------------------------------
# File Logger
# ---------------------------------------------------------
logger.add(
    Path(settings.log_dir) / "application.log",
    level=settings.log_level,
    rotation="10 MB",
    retention="30 days",
    compression="zip",
    enqueue=True,
    backtrace=True,
    diagnose=False,
    encoding="utf-8",
)


def get_logger(name: str):
    """
    Return a logger instance bound to the given module name.

    Example:
        logger = get_logger(__name__)
    """
    return logger.bind(module=name)