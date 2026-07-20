from torch import nn
from torchvision.models import (
    MobileNet_V3_Small_Weights,
    mobilenet_v3_small,
)


class MobileNetV3Classifier:
    """
    MobileNetV3 Small wrapper.

    Responsibilities
    ----------------
    - Load pretrained model
    - Replace classification head
    - Freeze / unfreeze layers
    - Provide model statistics
    """

    def __init__(
        self,
        num_classes: int = 2,
        pretrained: bool = True,
    ):

        weights = (
            MobileNet_V3_Small_Weights.DEFAULT
            if pretrained
            else None
        )

        self.model = mobilenet_v3_small(weights=weights)

        self._replace_classifier(num_classes)

    def _replace_classifier(self, num_classes: int):

        in_features = self.model.classifier[-1].in_features

        self.model.classifier[-1] = nn.Linear(
            in_features,
            num_classes,
        )

    # -----------------------------
    # Backbone
    # -----------------------------

    def freeze_backbone(self):

        for parameter in self.model.features.parameters():
            parameter.requires_grad = False

    def unfreeze_backbone(self):

        for parameter in self.model.features.parameters():
            parameter.requires_grad = True

    # -----------------------------
    # Classifier
    # -----------------------------

    def freeze_classifier(self):

        for parameter in self.model.classifier.parameters():
            parameter.requires_grad = False

    def unfreeze_classifier(self):

        for parameter in self.model.classifier.parameters():
            parameter.requires_grad = True

    # -----------------------------
    # Utilities
    # -----------------------------

    def trainable_parameters(self):

        return sum(
            parameter.numel()
            for parameter in self.model.parameters()
            if parameter.requires_grad
        )

    def total_parameters(self):

        return sum(
            parameter.numel()
            for parameter in self.model.parameters()
        )

    def summary(self):

        print("=" * 50)

        print("Model : MobileNetV3 Small")

        print(f"Total Parameters     : {self.total_parameters():,}")

        print(
            f"Trainable Parameters : {self.trainable_parameters():,}"
        )

        print("=" * 50)

    def get_model(self):

        return self.model