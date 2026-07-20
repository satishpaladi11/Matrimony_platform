from telethon import TelegramClient

from .config import TelegramConfig


def get_client() -> TelegramClient:
    return TelegramClient(
        TelegramConfig.SESSION_NAME,
        TelegramConfig.API_ID,
        TelegramConfig.API_HASH,
    )