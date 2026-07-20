from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.database.models.profile import Profile

from .base import Repository


class ProfileRepository(Repository[Profile]):
    def __init__(self):
        super().__init__(Profile)

    def find_by_phone(
        self,
        db: Session,
        phone: str,
    ) -> Profile | None:

        stmt = (
            select(Profile)
            .where(Profile.phone == phone)
        )

        return db.scalar(stmt)

    def search_name(
        self,
        db: Session,
        keyword: str,
    ):

        stmt = (
            select(Profile)
            .where(Profile.name.ilike(f"%{keyword}%"))
        )

        return list(db.scalars(stmt))