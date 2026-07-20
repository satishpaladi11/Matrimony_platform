from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
from .mixins import TimestampMixin, UUIDMixin


class Note(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "notes"

    profile_id: Mapped[str] = mapped_column(
        ForeignKey("profiles.id"),
        nullable=False,
    )

    note: Mapped[str] = mapped_column(Text)

    profile = relationship(
        "Profile",
        back_populates="notes",
    )