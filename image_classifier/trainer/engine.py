from pathlib import Path

import torch
from torch import nn
from torch.optim import AdamW
from tqdm import tqdm

from .callbacks import EarlyStopping, ModelCheckpoint
from .monitor import TrainingMonitor


class TrainingEngine:

    def __init__(
        self,
        model: nn.Module,
        train_loader,
        validation_loader,
        learning_rate: float,
        weight_decay: float,
        weights_directory: Path,
        outputs_directory: Path,
        device: str | None = None,
    ):

        self.device = torch.device(
            device
            if device
            else ("cuda" if torch.cuda.is_available() else "cpu")
        )

        self.model = model.to(self.device)

        self.train_loader = train_loader
        self.validation_loader = validation_loader

        self.loss_function = nn.CrossEntropyLoss()

        self.optimizer = AdamW(
            self.model.parameters(),
            lr=learning_rate,
            weight_decay=weight_decay,
        )

        self.scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(
            self.optimizer,
            mode="min",
            factor=0.5,
            patience=2,
        )

        self.monitor = TrainingMonitor()

        self.checkpoint = ModelCheckpoint(weights_directory)

        self.early_stopping = EarlyStopping(patience=5)

        self.outputs_directory = outputs_directory

    # ----------------------------------------------------

    def train(
        self,
        epochs: int,
    ):

        print(f"\nTraining on {self.device}\n")

        for epoch in range(1, epochs + 1):

            train_loss, train_accuracy = self._train_one_epoch()

            validation_loss, validation_accuracy = self._validate()

            self.scheduler.step(validation_loss)

            self.monitor.log_epoch(
                epoch,
                train_loss,
                train_accuracy,
                validation_loss,
                validation_accuracy,
            )

            self.checkpoint.save(
                self.model,
                validation_accuracy,
            )

            print(
                f"Epoch {epoch:02d} | "
                f"Train Loss: {train_loss:.4f} | "
                f"Train Acc: {train_accuracy:.4f} | "
                f"Val Loss: {validation_loss:.4f} | "
                f"Val Acc: {validation_accuracy:.4f}"
            )

            if self.early_stopping.should_stop(validation_loss):
                print("\nEarly stopping triggered.")
                break

        self.monitor.save_history(self.outputs_directory)
        self.monitor.save_loss_curve(self.outputs_directory)
        self.monitor.save_accuracy_curve(self.outputs_directory)

    # ----------------------------------------------------

    def _train_one_epoch(self):

        self.model.train()

        total_loss = 0
        correct = 0
        total = 0

        progress = tqdm(
            self.train_loader,
            desc="Training",
            leave=False,
        )

        for images, labels in progress:

            images = images.to(self.device)
            labels = labels.to(self.device)

            self.optimizer.zero_grad()

            outputs = self.model(images)

            loss = self.loss_function(outputs, labels)

            loss.backward()

            self.optimizer.step()

            total_loss += loss.item()

            predictions = outputs.argmax(dim=1)

            correct += (predictions == labels).sum().item()

            total += labels.size(0)

            progress.set_postfix(
                loss=f"{loss.item():.4f}"
            )

        return (
            total_loss / len(self.train_loader),
            correct / total,
        )

    # ----------------------------------------------------

    @torch.no_grad()
    def _validate(self):

        self.model.eval()

        total_loss = 0
        correct = 0
        total = 0

        for images, labels in self.validation_loader:

            images = images.to(self.device)
            labels = labels.to(self.device)

            outputs = self.model(images)

            loss = self.loss_function(outputs, labels)

            total_loss += loss.item()

            predictions = outputs.argmax(dim=1)

            correct += (predictions == labels).sum().item()

            total += labels.size(0)

        return (
            total_loss / len(self.validation_loader),
            correct / total,
        )