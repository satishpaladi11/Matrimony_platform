from backend.core.logger import get_logger
from backend.services.image_hash import ImageHashService

logger = get_logger(__name__)


class ImageProcessingPipeline:
    """
    Coordinates all image processing stages.
    """

    def __init__(self):
        self.hash_service = ImageHashService()

    def process(
        self,
        image_path: str,
    ):
        logger.info(
            f"Processing image: {image_path}"
        )

        image_hash = self.hash_service.generate_hash(
            image_path
        )

        logger.info(
            f"Image hash: {image_hash}"
        )

        return {
            "hash": image_hash,
        }