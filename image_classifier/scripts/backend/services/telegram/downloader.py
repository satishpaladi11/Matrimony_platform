from pathlib import Path

from telethon import TelegramClient

from backend.core.logger import get_logger
from backend.core.config import settings
from backend.database.session import SessionLocal
from .repository import TelegramRepository

logger = get_logger(__name__)


class TelegramDownloader:
    
    def __init__(
        self,
        client: TelegramClient,
    ):
        self.client = client

        self.download_path = Path(
            settings.raw_image_dir
        )

        self.download_path.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.repository = TelegramRepository()


    async def download_images(
        self,
        chat_id: int,
        limit: int = 1000,
    ):
        db = SessionLocal()
        downloaded_count = 0
        skipped_count = 0
        failed_count = 0
        try:

            logger.info(
                f"Downloading images from {chat_id}"
            )


            async for message in self.client.iter_messages(
                chat_id,
                limit=limit,
            ):

                if not message.photo:
                    continue


                if self.repository.exists_message(
                    db,
                    message.id,
                ):
                    skipped_count += 1
                    logger.info(
                        f"Skipping {message.id}"
                    )
                    continue

                try:

                    file_path = await self.client.download_media(
                        message,
                        file=self.download_path,
                    )

                    downloaded_count += 1

                except Exception as e:

                    failed_count += 1

                    logger.error(
                        f"Failed {message.id}: {e}"
                    )


                self.repository.save_message(
                    db,
                    message.id,
                    chat_id,
                    message.date,
                )

                logger.info(
                    f"Downloaded {file_path}"
                )



        finally:
            
            logger.info(
                f"""
                Sync Summary:
                Downloaded: {downloaded_count}
                Skipped: {skipped_count}
                Failed: {failed_count}
                """
            )
            db.close()