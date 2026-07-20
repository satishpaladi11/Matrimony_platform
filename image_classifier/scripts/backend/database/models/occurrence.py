from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base

from .mixins import TimestampMixin, UUIDMixin


class Occurrence(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "occurrences"

    profile_id: Mapped[str] = mapped_column(
        ForeignKey("profiles.id"),
        nullable=False,
    )

    image_id: Mapped[str] = mapped_column(
        ForeignKey("images.id"),
        nullable=False,
    )

    telegram_message_id: Mapped[str] = mapped_column(
        ForeignKey("telegram_messages.id"),
        nullable=False,
    )

    confidence: Mapped[float | None] = mapped_column(Float)

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    profile = relationship(
        "Profile",
        back_populates="occurrences",
    )

    image = relationship(
        "Image",
        back_populates="occurrence",
    )

    telegram_message = relationship("TelegramMessage")