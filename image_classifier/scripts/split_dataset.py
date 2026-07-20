from pathlib import Path
from sklearn.model_selection import train_test_split
import shutil
import random

# ----------------------------
# Configuration
# ----------------------------

RANDOM_SEED = 42

TRAIN_RATIO = 0.80
VALID_RATIO = 0.10
TEST_RATIO = 0.10

PROJECT_ROOT = Path(__file__).resolve().parent.parent

LABELED_DIR = PROJECT_ROOT / "dataset" / "labeled"

TRAIN_DIR = PROJECT_ROOT / "dataset" / "train"
VALID_DIR = PROJECT_ROOT / "dataset" / "validation"
TEST_DIR = PROJECT_ROOT / "dataset" / "test"

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

random.seed(RANDOM_SEED)


# ----------------------------
# Helpers
# ----------------------------

def clear_directory(directory: Path) -> None:
    if directory.exists():
        shutil.rmtree(directory)

    directory.mkdir(parents=True, exist_ok=True)


def copy_images(images: list[Path], destination: Path) -> None:
    destination.mkdir(parents=True, exist_ok=True)

    for image in images:
        shutil.copy2(image, destination / image.name)


# ----------------------------
# Main
# ----------------------------

def split_class(class_name: str) -> None:

    source = LABELED_DIR / class_name

    images = [
        image
        for image in source.iterdir()
        if image.suffix.lower() in IMAGE_EXTENSIONS
    ]

    if len(images) == 0:
        print(f"No images found in {class_name}")
        return

    train_images, temp_images = train_test_split(
        images,
        train_size=TRAIN_RATIO,
        random_state=RANDOM_SEED,
        shuffle=True,
    )

    valid_size = VALID_RATIO / (VALID_RATIO + TEST_RATIO)

    valid_images, test_images = train_test_split(
        temp_images,
        train_size=valid_size,
        random_state=RANDOM_SEED,
        shuffle=True,
    )

    copy_images(train_images, TRAIN_DIR / class_name)
    copy_images(valid_images, VALID_DIR / class_name)
    copy_images(test_images, TEST_DIR / class_name)

    print(f"\n{class_name}")
    print(f"Train      : {len(train_images)}")
    print(f"Validation : {len(valid_images)}")
    print(f"Test       : {len(test_images)}")


def main():

    clear_directory(TRAIN_DIR)
    clear_directory(VALID_DIR)
    clear_directory(TEST_DIR)

    classes = [
        folder.name
        for folder in LABELED_DIR.iterdir()
        if folder.is_dir()
    ]

    for class_name in classes:
        split_class(class_name)

    print("\nDataset split completed.")


if __name__ == "__main__":
    main()