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