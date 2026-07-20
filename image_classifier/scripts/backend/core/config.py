from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # ==========================================================
    # Application
    # ==========================================================
    app_name: str = Field(alias="APP_NAME")
    app_version: str = Field(alias="APP_VERSION")
    environment: str = Field(alias="ENVIRONMENT")
    debug: bool = Field(alias="DEBUG")

    # ==========================================================
    # Database
    # ==========================================================
    database_url: str = Field(alias="DATABASE_URL")

    # ==========================================================
    # Telegram
    # ==========================================================
    telegram_api_id: int = Field(alias="TELEGRAM_API_ID")
    telegram_api_hash: str = Field(alias="TELEGRAM_API_HASH")
    telegram_phone_number: str = Field(alias="TELEGRAM_PHONE_NUMBER")
    telegram_chat_id: int = Field(alias="TELEGRAM_CHAT_ID")

    # ==========================================================
    # Storage
    # ==========================================================
    raw_image_dir: str = Field(alias="RAW_IMAGE_DIR")
    processed_image_dir: str = Field(alias="PROCESSED_IMAGE_DIR")
    ocr_json_dir: str = Field(alias="OCR_JSON_DIR")
    embedding_dir: str = Field(alias="EMBEDDING_DIR")
    thumbnail_dir: str = Field(alias="THUMBNAIL_DIR")
    log_dir: str = Field(alias="LOG_DIR")
    export_dir: str = Field(alias="EXPORT_DIR")

    # ==========================================================
    # OCR
    # ==========================================================
    ocr_language: str = Field(alias="OCR_LANGUAGE")
    ocr_use_gpu: bool = Field(alias="OCR_USE_GPU")

    # ==========================================================
    # Face Recognition
    # ==========================================================
    face_model: str = Field(alias="FACE_MODEL")
    face_match_threshold: float = Field(alias="FACE_MATCH_THRESHOLD")

    # ==========================================================
    # Duplicate Detection
    # ==========================================================
    name_match_threshold: int = Field(alias="NAME_MATCH_THRESHOLD")
    image_hash_threshold: int = Field(alias="IMAGE_HASH_THRESHOLD")

    # ==========================================================
    # Logging
    # ==========================================================
    log_level: str = Field(alias="LOG_LEVEL")


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()


settings = get_settings()