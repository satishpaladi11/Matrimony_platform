from torchvision import transforms


class ImageTransforms:
    """
    Provides image transformations for
    training, validation and inference.
    """

    def __init__(self, image_size: int = 224):
        self.image_size = image_size

    def train(self):
        return transforms.Compose(
            [
                transforms.Resize((self.image_size, self.image_size)),

                transforms.RandomHorizontalFlip(p=0.5),

                transforms.RandomRotation(5),

                transforms.ColorJitter(
                    brightness=0.15,
                    contrast=0.15,
                    saturation=0.10,
                    hue=0.02,
                ),

                transforms.ToTensor(),

                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225],
                ),
            ]
        )

    def validation(self):
        return transforms.Compose(
            [
                transforms.Resize((self.image_size, self.image_size)),

                transforms.ToTensor(),

                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225],
                ),
            ]
        )

    def inference(self):
        return self.validation()