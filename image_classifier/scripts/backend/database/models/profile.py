from datetime import date, time

from sqlalchemy import Date, Integer, String, Time
from sqlalchemy import Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.database.base import Base

from backend.core.enums import ProfileStatus
from .mixins import TimestampMixin, UUIDMixin


class Profile(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "profiles"

    name: Mapped[str] = mapped_column(String(100))
    surname: Mapped[str] = mapped_column(String(100))

    dob: Mapped[date | None] = mapped_column(Date)
    age: Mapped[int | None] = mapped_column(Integer)

    birth_time: Mapped[time | None] = mapped_column(Time)

    height: Mapped[str | None] = mapped_column(String(20))
    color: Mapped[str | None] = mapped_column(String(50))

    rasi: Mapped[str | None] = mapped_column(String(50))
    nakshatram: Mapped[str | None] = mapped_column(String(50))

    education: Mapped[str | None] = mapped_column(String(255))

    company: Mapped[str | None] = mapped_column(String(255))
    designation: Mapped[str | None] = mapped_column(String(255))

    salary: Mapped[str | None] = mapped_column(String(100))

    working_location: Mapped[str | None] = mapped_column(String(255))
    native_place: Mapped[str | None] = mapped_column(String(255))
    current_place: Mapped[str | None] = mapped_column(String(255))

    father_name: Mapped[str | None] = mapped_column(String(255))
    father_occupation: Mapped[str | None] = mapped_column(String(255))

    mother_name: Mapped[str | None] = mapped_column(String(255))
    mother_occupation: Mapped[str | None] = mapped_column(String(255))

    brothers: Mapped[int | None] = mapped_column(Integer)
    sisters: Mapped[int | None] = mapped_column(Integer)

    phone: Mapped[str | None] = mapped_column(
        String(20),
        index=True,
    )

    renew_count: Mapped[int] = mapped_column(
        Integer,
        default=1,
    )

    status: Mapped[ProfileStatus] = mapped_column(
        SqlEnum(ProfileStatus),
        default=ProfileStatus.ACTIVE,
    )

    occurrences = relationship(
        "Occurrence",
        back_populates="profile",
        cascade="all, delete-orphan",
    )

    notes = relationship(
        "Note",
        back_populates="profile",
        cascade="all, delete-orphan",
    )

    bookmarks = relationship(
        "Bookmark",
        back_populates="profile",
        cascade="all, delete-orphan",
    )

    marriage = relationship(
        "Marriage",
        back_populates="profile",
        uselist=False,
    )