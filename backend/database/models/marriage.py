from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
from .mixins import TimestampMixin, UUIDMixin


class Marriage(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "marriages"

    profile_id: Mapped[str] = mapped_column(
        ForeignKey("profiles.id"),
        nullable=False,
        unique=True,
    )

    image_id: Mapped[str] = mapped_column(
        ForeignKey("images.id"),
        nullable=False,
    )

    confidence: Mapped[float] = mapped_column(Float)

    detected_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    profile = relationship(
        "Profile",
        back_populates="marriage",
    )

    image = relationship(
        "Image",
        back_populates="marriage",
    )