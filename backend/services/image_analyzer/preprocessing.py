import cv2

from backend.core.logger import get_logger

logger = get_logger(__name__)


class ImagePreprocessor:

    def preprocess(
        self,
        image,
    ):

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY,
        )

        blur = cv2.GaussianBlur(
            gray,
            (5, 5),
            0,
        )

        return blur