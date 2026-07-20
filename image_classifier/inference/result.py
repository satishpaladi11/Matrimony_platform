from dataclasses import dataclass
from enum import Enum


class ImageType(Enum):

    PROFILE = "PROFILE"

    NOT_PROFILE = "NOT_PROFILE"


@dataclass(slots=True)
class PredictionResult:

    label: ImageType

    confidence: float