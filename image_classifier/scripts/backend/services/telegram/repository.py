from datetime import datetime

from sqlalchemy.orm import Session

from backend.database.models.telegram_message import TelegramMessage
from backend.database.models.image import Image


class TelegramRepository:

    def save_message(
        self,
        db: Session,
        telegram_id: int,
        chat_id: int,
        uploaded_at: datetime,
    ) -> TelegramMessage:

        existing = (
            db.query(TelegramMessage)
            .filter(
                TelegramMessage.telegram_message_id
                == telegram_id
            )
            .first()
        )

        if existing:
            return existing


        message = TelegramMessage(
            telegram_message_id=telegram_id,
            chat_id=chat_id,
            uploaded_at=uploaded_at,
        )

        db.add(message)
        db.commit()
        db.refresh(message)

        return message


    def save_image(
        self,
        db: Session,
        telegram_message_id: str,
        raw_path: str,
    ) -> Image:

        image = Image(
            telegram_message_id=telegram_message_id,
            raw_path=raw_path,

            # temporary values
            classification="UNKNOWN",
            processed_path="",
            thumbnail_path="",
            ocr_json_path="",
            embedding_path="",
            image_hash="",
            ocr_completed=False,
            duplicate_checked=False,
        )

        db.add(image)
        db.commit()
        db.refresh(image)

        return image
    
    def exists_message(
        self,
        db: Session,
        telegram_id: int,
    ) -> bool:

        return (
            db.query(TelegramMessage)
            .filter(
                TelegramMessage.telegram_message_id
                == telegram_id
            )
            .first()
            is not None
        )