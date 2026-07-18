from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.database.base import Base

ModelType = TypeVar("ModelType", bound=Base)


class Repository(Generic[ModelType]):
    def __init__(self, model: type[ModelType]):
        self.model = model

    def get(self, db: Session, obj_id: str):
        return db.get(self.model, obj_id)

    def get_all(
        self,
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ):
        stmt = (
            select(self.model)
            .offset(skip)
            .limit(limit)
        )

        return list(db.scalars(stmt))

    def create(self, db: Session, obj):
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def update(self, db: Session):
        db.commit()

    def delete(self, db: Session, obj):
        db.delete(obj)
        db.commit()