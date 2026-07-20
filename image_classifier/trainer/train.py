from image_classifier.utils.config import Config

from image_classifier.trainer.dataloaders import DatasetLoader
from image_classifier.trainer.engine import TrainingEngine

from image_classifier.models.factory import ModelFactory
from image_classifier.trainer.evaluator import Evaluator


def main():

    print("=" * 60)
    print("Matrimony Image Classifier")
    print("=" * 60)

    loader = DatasetLoader(
        dataset_root=Config.dataset.root,
        image_size=Config.training.image_size,
        batch_size=Config.training.batch_size,
        num_workers=Config.training.num_workers,
    )

    (
        train_loader,
        validation_loader,
        test_loader,
        classes,
        mapping,
    ) = loader.create()

    print("\nDataset Loaded")

    print(f"Classes : {classes}")

    model = ModelFactory.create(
        name=Config.model.name,
        num_classes=len(classes),
        pretrained=Config.model.pretrained,
    )

    engine = TrainingEngine(
        model=model,
        train_loader=train_loader,
        validation_loader=validation_loader,
        learning_rate=Config.training.learning_rate,
        weight_decay=Config.training.weight_decay,
        weights_directory=Config.paths.weights_dir,
        outputs_directory=Config.paths.outputs_dir,
    )

    engine.train(
        epochs=Config.training.epochs,
    )

    print("\nTraining Finished")

    evaluator = Evaluator(
        model,
        test_loader,
        classes,
    )

    evaluator.load_weights(
        Config.paths.weights_dir / "best_model.pth"
    )

    evaluator.evaluate()


if __name__ == "__main__":
    main()