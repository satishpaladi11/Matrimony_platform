import cv2

from backend.core.logger import get_logger

logger = get_logger(__name__)


class DocumentDetector:

    def detect(
        self,
        image,
    ):

        edges = cv2.Canny(
            image,
            50,
            150,
        )

        contours, _ = cv2.findContours(
            edges,
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE,
        )

        logger.info(
            f"Detected {len(contours)} contours."
        )

        return contours