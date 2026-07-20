from pathlib import Path

from PIL import Image
from torch.utils.data import Dataset


class ImageDataset(Dataset):

    def __init__(
        self,
        root: Path,
        transform=None,
    ):

        self.transform = transform

        self.classes = sorted(
            [
                directory.name
                for directory in root.iterdir()
                if directory.is_dir()
            ]
        )

        self.class_to_idx = {
            class_name: index
            for index, class_name in enumerate(self.classes)
        }

        self.samples = []

        for class_name in self.classes:

            class_directory = root / class_name

            for image_path in class_directory.glob("*"):

                if image_path.suffix.lower() not in (
                    ".jpg",
                    ".jpeg",
                    ".png",
                    ".bmp",
                    ".webp",
                ):
                    continue

                self.samples.append(
                    (
                        image_path,
                        self.class_to_idx[class_name],
                    )
                )

    def __len__(self):

        return len(self.samples)

    def __getitem__(self, index):

        image_path, label = self.samples[index]

        image = Image.open(image_path).convert("RGB")

        if self.transform:
            image = self.transform(image)

        return image, label, image_path