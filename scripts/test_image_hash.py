from backend.services.image_hash import ImageHashService


def main():

    service = ImageHashService()

    image_path = (
        "storage/raw/telegram/"
        "photo_2026-07-15_15-19-16 (1).jpg"
    )

    result = service.generate_hash(
        image_path
    )

    print(
        f"Hash: {result}"
    )


if __name__ == "__main__":
    main()