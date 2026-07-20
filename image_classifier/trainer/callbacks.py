from pathlib import Path

import torch


class ModelCheckpoint:

    def __init__(
        self,
        save_directory: Path,
        filename: str = "best_model.pth",
    ):

        self.save_directory = Path(save_directory)

        self.save_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.filepath = self.save_directory / filename

        self.best_accuracy = 0.0

    def save(
        self,
        model,
        accuracy: float,
    ):

        if accuracy <= self.best_accuracy:
            return False

        self.best_accuracy = accuracy

        torch.save(
            model.state_dict(),
            self.filepath,
        )

        print(
            f"\n✔ Best Model Saved "
            f"(Validation Accuracy = {accuracy:.4f})"
        )

        return True

class EarlyStopping:

    def __init__(self, patience: int = 5):

        self.patience = patience

        self.best_loss = float("inf")

        self.counter = 0

    def should_stop(self, validation_loss: float):

        if validation_loss < self.best_loss:

            self.best_loss = validation_loss

            self.counter = 0

            return False

        self.counter += 1

        return self.counter >= self.patience