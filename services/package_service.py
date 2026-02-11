from repositories import package_repository
from services.image_upload import upload_image


def create_package(name: str, description: str, image_file):
    if not name:
        raise ValueError("Package name is required")

    if not image_file:
        raise ValueError("Image is required")

    image_url = upload_image(image_file)

    return package_repository.create_package(
        name=name,
        description=description,
        image_url=image_url
    )


def get_all_packages():
    return package_repository.get_all_packages()


def get_package_by_id(package_id: int):
    return package_repository.get_package_by_id(package_id)


def delete_package(package_id: int):
    return package_repository.delete_package(package_id)
