from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base
from .mixins import TimestampMixin, UUIDMixin


class Bookmark(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "bookmarks"

    profile_id: Mapped[str] = mapped_column(
        ForeignKey("profiles.id"),
        nullable=False,
        unique=True,
    )

    profile = relationship(
        "Profile",
        back_populates="bookmarks",
    )