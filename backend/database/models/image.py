from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
from .mixins import UUIDMixin, TimestampMixin


class Image(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "images"

    telegram_message_id: Mapped[str] = mapped_column(
        ForeignKey("telegram_messages.id"),
        nullable=False,
    )

    classification: Mapped[str] = mapped_column(
        String(30),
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

    ocr_completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    duplicate_checked: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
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