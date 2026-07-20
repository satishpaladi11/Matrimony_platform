from backend.core.config import settings


class TelegramConfig:

    API_ID = settings.telegram_api_id

    API_HASH = settings.telegram_api_hash

    PHONE = settings.telegram_phone_number

    CHAT_ID = settings.telegram_chat_id

    SESSION_NAME = "matrimony_sync"