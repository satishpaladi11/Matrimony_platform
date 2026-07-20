from .mobilenetv3 import MobileNetV3Classifier


class ModelFactory:

    @staticmethod
    def create(
        name: str,
        num_classes: int,
        pretrained: bool = True,
    ):

        name = name.lower()

        if name == "mobilenetv3_small":
            return MobileNetV3Classifier(
                num_classes=num_classes,
                pretrained=pretrained,
            ).get_model()

        raise ValueError(
            f"Unknown model '{name}'"
        )