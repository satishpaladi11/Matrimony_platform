from pathlib import Path

import cv2

from backend.core.enums import ImageType
from backend.core.logger import get_logger

from .preprocessing import ImagePreprocessor
from .document_detector import DocumentDetector

logger = get_logger(__name__)


class ImageAnalyzer:

    def __init__(self):

        self.preprocessor = ImagePreprocessor()
        self.detector = DocumentDetector()

    def analyze(
        self,
        image_path: str,
    ) -> ImageType:

        image = cv2.imread(
            str(Path(image_path))
        )

        if image is None:
            raise ValueError(
                f"Unable to load {image_path}"
            )

        processed = self.preprocessor.preprocess(
            image
        )

        contours = self.detector.detect(
            processed
        )

        logger.info(
            f"Analyzer found {len(contours)} contours."
        )

        #
        # Next step:
        # classify DOCUMENT vs PHOTOGRAPH
        #

        return ImageType.UNKNOWN