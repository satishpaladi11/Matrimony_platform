from image_classifier.utils.config import Config
from image_classifier.trainer.dataloaders import DatasetLoader
from image_classifier.models.factory import ModelFactory
from image_classifier.trainer.evaluator import Evaluator


def main():

    loader = DatasetLoader(
        dataset_root=Config.dataset.root,
        image_size=Config.training.image_size,
        batch_size=Config.training.batch_size,
        num_workers=Config.training.num_workers,
    )

    _, _, test_loader, classes, _ = loader.create()

    model = ModelFactory.create(
        name=Config.model.name,
        num_classes=len(classes),
        pretrained=False,
    )

    evaluator = Evaluator(
        model=model,
        test_loader=test_loader,
        class_names=classes,
    )

    evaluator.load_weights(
        Config.paths.weights_dir / "best_model.pth"
    )

    evaluator.evaluate()


if __name__ == "__main__":
    main()