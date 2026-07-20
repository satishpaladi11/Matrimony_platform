import asyncio

from backend.services.telegram.client import get_client
from backend.services.telegram.service import TelegramService
from backend.services.telegram.config import TelegramConfig


async def main():
    client = get_client()

    telegram = TelegramService(
        client=client,
        chat_id=TelegramConfig.CHAT_ID,
    )

    await telegram.connect()

    await telegram.download_images()

    await telegram.disconnect()


if __name__ == "__main__":
    asyncio.run(main())