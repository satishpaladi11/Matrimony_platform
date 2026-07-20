from pathlib import Path
import json
import shutil

import torch
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)

from image_classifier.utils.config import Config


class Evaluator:

    def __init__(
        self,
        model,
        test_loader,
        class_names,
        device=None,
    ):

        self.device = torch.device(
            device
            if device
            else ("cuda" if torch.cuda.is_available() else "cpu")
        )

        self.model = model.to(self.device)

        self.test_loader = test_loader

        self.class_names = class_names

        self.output_dir = Config.paths.outputs_dir

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def load_weights(
        self,
        weights_path: Path,
    ):

        checkpoint = torch.load(
            weights_path,
            map_location=self.device,
        )

        if "model_state_dict" in checkpoint:
            self.model.load_state_dict(
                checkpoint["model_state_dict"]
            )
        else:
            self.model.load_state_dict(checkpoint)

    @torch.no_grad()
    def evaluate(self):

        self.model.eval()

        y_true = []

        y_pred = []

        for images, labels in self.test_loader:

            images = images.to(self.device)

            outputs = self.model(images)

            predictions = outputs.argmax(dim=1).cpu()

            y_true.extend(labels.tolist())

            y_pred.extend(predictions.tolist())

        accuracy = accuracy_score(
            y_true,
            y_pred,
        )

        report = classification_report(
            y_true,
            y_pred,
            target_names=self.class_names,
            digits=4,
        )

        matrix = confusion_matrix(
            y_true,
            y_pred,
        )

        print("\n=========================")
        print("TEST RESULTS")
        print("=========================")

        print(f"Accuracy : {accuracy:.4f}")

        print(report)

        with open(
            self.output_dir / "classification_report.txt",
            "w",
        ) as file:

            file.write(report)

        with open(
            self.output_dir / "metrics.json",
            "w",
        ) as file:

            json.dump(
                {
                    "accuracy": accuracy,
                    "confusion_matrix": matrix.tolist(),
                },
                file,
                indent=4,
            )

        return accuracy