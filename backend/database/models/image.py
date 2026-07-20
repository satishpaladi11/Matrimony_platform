from sqlalchemy import Boolean, ForeignKey, String, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
from .mixins import UUIDMixin, TimestampMixin
from backend.core.enums import ImageProcessingStatus, ImageType

class Image(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "images"

    telegram_message_id: Mapped[str] = mapped_column(
        ForeignKey("telegram_messages.id"),
        nullable=False,
    )

    raw_path: Mapped[str] = mapped_column(
        String(500),
    )

    processed_path: Mapped[str] = mapped_column(
        String(500),
    )

    thumbnail_path: Mapped[str] = mapped_column(
        String(500),
    )

    ocr_json_path: Mapped[str] = mapped_column(
        String(500),
    )

    embedding_path: Mapped[str] = mapped_column(
        String(500),
    )

    image_hash: Mapped[str] = mapped_column(
        String(128),
    )

    telegram_message = relationship(
        "TelegramMessage",
        back_populates="images",
    )

    occurrence = relationship(
        "Occurrence",
        back_populates="image",
        uselist=False,
    )

    marriage = relationship(
        "Marriage",
        back_populates="image",
        uselist=False,
    )
    
    ocr_completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    duplicate_checked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )
    
    processing_status: Mapped[ImageProcessingStatus] = mapped_column(
        Enum(ImageProcessingStatus),
        default=ImageProcessingStatus.PENDING,
        nullable=False,
    )

    image_type: Mapped[ImageType] = mapped_column(
        Enum(ImageType),
        default=ImageType.UNKNOWN,
        nullable=False,
    )