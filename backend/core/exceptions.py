"""
Custom application exceptions.
"""


class MPIPException(Exception):
    """Base exception for the application."""


class OCRException(MPIPException):
    """OCR related exception."""


class DuplicateDetectionException(MPIPException):
    """Duplicate engine exception."""


class TelegramSyncException(MPIPException):
    """Telegram sync exception."""


class MarriageDetectionException(MPIPException):
    """Marriage detection exception."""