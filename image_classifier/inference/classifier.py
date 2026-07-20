from pathlib import Path

import torch

from image_classifier.models.factory import ModelFactory
from image_classifier.utils.config import Config

from .preprocessing import ImagePreprocessor
from .result import ImageType, PredictionResult


class ImageClassifier:

    def __init__(self):

        self.device = torch.device(
            "cuda"
            if torch.cuda.is_available()
            else "cpu"
        )

        self.model = ModelFactory.create(
            name=Config.model.name,
            num_classes=2,
            pretrained=False,
        )

        checkpoint = torch.load(
            Config.paths.weights_dir / "best_model.pth",
            map_location=self.device,
        )

        if "model_state_dict" in checkpoint:
            self.model.load_state_dict(
                checkpoint["model_state_dict"]
            )
        else:
            self.model.load_state_dict(checkpoint)

        self.model.to(self.device)

        self.model.eval()

        self.preprocessor = ImagePreprocessor(
            Config.training.image_size
        )

    @torch.no_grad()
    def predict(
        self,
        image_path: str | Path,
    ) -> PredictionResult:

        tensor = self.preprocessor.preprocess(
            image_path,
        )

        tensor = tensor.to(self.device)

        logits = self.model(tensor)

        probabilities = torch.softmax(
            logits,
            dim=1,
        )

        confidence, prediction = probabilities.max(dim=1)

        label = (
            ImageType.PROFILE
            if prediction.item() == 1
            else ImageType.NOT_PROFILE
        )

        return PredictionResult(
            label=label,
            confidence=float(confidence.item()),
        )