from telethon import TelegramClient
from .dialogs import print_groups
from .downloader import TelegramDownloader
from backend.core.logger import get_logger

logger = get_logger(__name__)


class TelegramService:

    def __init__(self, client: TelegramClient,chat_id: int):
        self.client = client
        self.chat_id = chat_id

    async def connect(self) -> None:
        await self.client.start()

        me = await self.client.get_me()

        logger.info(f"Connected as {me.first_name} ({me.phone})")

    async def disconnect(self) -> None:
        await self.client.disconnect()

        logger.info("Telegram disconnected.")
    
    async def show_groups(self):
        await print_groups(
            self.client
        )
    
    async def download_images(self):

        downloader = TelegramDownloader(
            self.client
        )

        await downloader.download_images(
            self.chat_id
        )