from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)


class TrainingMonitor:

    def __init__(self):

        self.history = []

    # ---------------------------------
    # Epoch Statistics
    # ---------------------------------

    def log_epoch(
        self,
        epoch: int,
        train_loss: float,
        train_accuracy: float,
        validation_loss: float,
        validation_accuracy: float,
    ):

        self.history.append(
            {
                "epoch": epoch,
                "train_loss": train_loss,
                "train_accuracy": train_accuracy,
                "validation_loss": validation_loss,
                "validation_accuracy": validation_accuracy,
            }
        )

    # ---------------------------------
    # Metrics
    # ---------------------------------

    @staticmethod
    def accuracy(
        y_true,
        y_pred,
    ):

        return accuracy_score(
            y_true,
            y_pred,
        )

    @staticmethod
    def classification_report(
        y_true,
        y_pred,
        class_names,
    ):

        return classification_report(
            y_true,
            y_pred,
            target_names=class_names,
            digits=4,
        )

    @staticmethod
    def confusion_matrix(
        y_true,
        y_pred,
    ):

        return confusion_matrix(
            y_true,
            y_pred,
        )

    # ---------------------------------
    # Save CSV
    # ---------------------------------

    def save_history(
        self,
        output_directory: Path,
    ):

        output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        dataframe = pd.DataFrame(
            self.history,
        )

        dataframe.to_csv(
            output_directory / "training_history.csv",
            index=False,
        )

    # ---------------------------------
    # Curves
    # ---------------------------------

    def save_loss_curve(
        self,
        output_directory: Path,
    ):

        dataframe = pd.DataFrame(self.history)

        plt.figure(figsize=(8, 5))

        plt.plot(
            dataframe["epoch"],
            dataframe["train_loss"],
            label="Train",
        )

        plt.plot(
            dataframe["epoch"],
            dataframe["validation_loss"],
            label="Validation",
        )

        plt.xlabel("Epoch")

        plt.ylabel("Loss")

        plt.title("Loss")

        plt.legend()

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            output_directory / "loss_curve.png"
        )

        plt.close()

    def save_accuracy_curve(
        self,
        output_directory: Path,
    ):

        dataframe = pd.DataFrame(self.history)

        plt.figure(figsize=(8, 5))

        plt.plot(
            dataframe["epoch"],
            dataframe["train_accuracy"],
            label="Train",
        )

        plt.plot(
            dataframe["epoch"],
            dataframe["validation_accuracy"],
            label="Validation",
        )

        plt.xlabel("Epoch")

        plt.ylabel("Accuracy")

        plt.title("Accuracy")

        plt.legend()

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            output_directory / "accuracy_curve.png"
        )

        plt.close()

    # ---------------------------------
    # Confusion Matrix
    # ---------------------------------

    def save_confusion_matrix(
        self,
        y_true,
        y_pred,
        class_names,
        output_directory: Path,
    ):

        matrix = confusion_matrix(
            y_true,
            y_pred,
        )

        display = ConfusionMatrixDisplay(
            confusion_matrix=matrix,
            display_labels=class_names,
        )

        display.plot()

        plt.tight_layout()

        plt.savefig(
            output_directory / "confusion_matrix.png"
        )

        plt.close()