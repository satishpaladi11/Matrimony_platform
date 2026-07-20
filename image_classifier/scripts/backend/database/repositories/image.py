from sqlalchemy.orm import Session

from backend.database.models.image import Image


class ImageRepository:

    def __init__(self, db: Session):
        self.db = db


    def exists_by_hash(
        self,
        image_hash: str
    ) -> bool:

        result = (
            self.db.query(Image)
            .filter(
                Image.image_hash == image_hash
            )
            .first()
        )

        return result is not None