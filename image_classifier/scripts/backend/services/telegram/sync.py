import asyncio

from .client import get_client
from .service import TelegramService
from .config import TelegramConfig


async def run() -> None:

    client = get_client()

    telegram = TelegramService(client,TelegramConfig.CHAT_ID)

    await telegram.connect()

    await telegram.download_images()

    await telegram.disconnect()


def main() -> None:
    asyncio.run(run())