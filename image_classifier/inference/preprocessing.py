from PIL import Image
from torchvision import transforms


class ImagePreprocessor:

    def __init__(self, image_size: int = 224):

        self.transform = transforms.Compose([
            transforms.Resize((image_size, image_size)),
            transforms.ToTensor(),
            transforms.Normalize(
                [0.485, 0.456, 0.406],
                [0.229, 0.224, 0.225],
            ),
        ])

    def preprocess(self, image_path):

        image = Image.open(image_path).convert("RGB")

        tensor = self.transform(image)

        return tensor.unsqueeze(0)