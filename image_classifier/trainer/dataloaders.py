from pathlib import Path
import torch
from torch.utils.data import DataLoader
from torchvision.datasets import ImageFolder

from .augmentations import ImageTransforms
from image_classifier.utils.config import Config

class DatasetLoader:
    """
    Creates train, validation and test dataloaders.

    Dataset Structure

    dataset/
        train/
            PROFILE/
            NOT_PROFILE/

        validation/
            PROFILE/
            NOT_PROFILE/

        test/
            PROFILE/
            NOT_PROFILE/
    """

    def __init__(
        self,
        dataset_root: str = Config.dataset.root,
        image_size: int = Config.training.image_size,
        batch_size: int = Config.training.batch_size,
        num_workers: int = Config.training.num_workers,
    ):
        

        self.dataset_root = Path(dataset_root)

        self.batch_size = batch_size
        self.num_workers = num_workers

        transforms = ImageTransforms(image_size)

        self.train_transform = transforms.train()
        self.validation_transform = transforms.validation()
        self.test_transform = transforms.validation()

    def create(self):

        train_dataset = ImageFolder(
            self.dataset_root / "train",
            transform=self.train_transform,
        )

        validation_dataset = ImageFolder(
            self.dataset_root / "validation",
            transform=self.validation_transform,
        )

        test_dataset = ImageFolder(
            self.dataset_root / "test",
            transform=self.test_transform,
        )

        train_loader = DataLoader(
            train_dataset,
            batch_size=self.batch_size,
            shuffle=True,
            num_workers=self.num_workers,
            pin_memory=torch.cuda.is_available()
        )

        validation_loader = DataLoader(
            validation_dataset,
            batch_size=self.batch_size,
            shuffle=False,
            num_workers=self.num_workers,
            pin_memory=torch.cuda.is_available()
        )

        test_loader = DataLoader(
            test_dataset,
            batch_size=self.batch_size,
            shuffle=False,
            num_workers=self.num_workers,
            pin_memory=torch.cuda.is_available()
        )

        return (
            train_loader,
            validation_loader,
            test_loader,
            train_dataset.classes,
            train_dataset.class_to_idx,
        )