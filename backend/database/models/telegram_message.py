from datetime import datetime

from sqlalchemy import BigInteger, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
from .mixins import UUIDMixin, TimestampMixin


class TelegramMessage(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "telegram_messages"

    telegram_message_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        nullable=False,
    )

    chat_id: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
    )

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    images = relationship(
        "Image",
        back_populates="telegram_message",
        cascade="all, delete-orphan",
    )