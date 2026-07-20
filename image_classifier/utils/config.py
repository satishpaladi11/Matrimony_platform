from dataclasses import dataclass
from pathlib import Path
import platform


@dataclass(frozen=True)
class DatasetConfig:
    root: Path
    train_dir: Path
    validation_dir: Path
    test_dir: Path


@dataclass(frozen=True)
class TrainingConfig:
    image_size: int = 224
    batch_size: int = 32
    epochs: int = 25

    learning_rate: float = 3e-4
    weight_decay: float = 1e-4

    num_workers: int = (
        0 if platform.system() == "Windows" else 4
    )

    pin_memory: bool = False


@dataclass(frozen=True)
class ModelConfig:
    name: str = "mobilenetv3_small"
    pretrained: bool = True
    num_classes: int = 2


@dataclass(frozen=True)
class PathConfig:
    base_dir: Path
    weights_dir: Path
    outputs_dir: Path


class Config:

    BASE_DIR = Path(__file__).resolve().parent.parent

    dataset = DatasetConfig(
        root=BASE_DIR / "dataset",
        train_dir=BASE_DIR / "dataset" / "train",
        validation_dir=BASE_DIR / "dataset" / "validation",
        test_dir=BASE_DIR / "dataset" / "test",
    )

    training = TrainingConfig()

    model = ModelConfig()

    paths = PathConfig(
        base_dir=BASE_DIR,
        weights_dir=BASE_DIR / "weights",
        outputs_dir=BASE_DIR / "outputs",
    )