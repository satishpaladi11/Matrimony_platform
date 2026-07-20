from enum import Enum


class ImageClassification(str, Enum):
    PROFILE = "PROFILE"
    ADVERTISEMENT = "ADVERTISEMENT"
    MARRIAGE = "MARRIAGE"
    FESTIVAL = "FESTIVAL"
    UNKNOWN = "UNKNOWN"


class ProfileStatus(str, Enum):
    ACTIVE = "ACTIVE"
    MARRIED = "MARRIED"
    DUPLICATE = "DUPLICATE"
    ARCHIVED = "ARCHIVED"
    REMOVED = "REMOVED"

class ImageProcessingStatus(str, Enum):
    PENDING = "PENDING"
    ANALYZED = "ANALYZED"
    OCR_DONE = "OCR_DONE"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class ImageType(str, Enum):
    UNKNOWN = "UNKNOWN"
    DOCUMENT = "DOCUMENT"
    PHOTOGRAPH = "PHOTOGRAPH"


class DocumentType(str, Enum):
    UNKNOWN = "UNKNOWN"
    PROFILE = "PROFILE"
    ADVERTISEMENT = "ADVERTISEMENT"
    WEDDING_CARD = "WEDDING_CARD"