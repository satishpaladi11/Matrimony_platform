from pathlib import Path

from PIL import Image
import imagehash

from backend.core.logger import logger


class ImageHashService:
    """
    Generates perceptual hash for images.
    Used to detect duplicate images.
    """

    def generate_hash(
        self,
        image_path: str,
    ) -> str:

        try:
            image = Image.open(
                Path(image_path)
            )

            hash_value = str(
                imagehash.phash(image)
            )

            logger.info(
                f"Generated image hash: {hash_value}"
            )

            return hash_value

        except Exception as error:

            logger.error(
                f"Image hash generation failed: {error}"
            )

            raise