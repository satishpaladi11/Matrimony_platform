from telethon import TelegramClient

from backend.core.logger import get_logger

logger = get_logger(__name__)


async def list_groups(
    client: TelegramClient,
):

    dialogs = await client.get_dialogs()

    groups = []

    for dialog in dialogs:

        if dialog.is_group:

            groups.append(
                {
                    "id": dialog.id,
                    "name": dialog.name,
                }
            )

    return groups


async def print_groups(
    client: TelegramClient,
):

    groups = await list_groups(client)

    logger.info(
        f"Found {len(groups)} groups"
    )

    for index, group in enumerate(groups):

        print(
            f"{index}: {group['name']} "
            f"(ID: {group['id']})"
        )