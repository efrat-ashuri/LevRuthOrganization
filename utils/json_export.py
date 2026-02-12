# utils/json_export.py
import json
from repositories.package_repository import PackageRepository
from sqlalchemy.orm import Session


def export_packages_to_json(db: Session, filename="packages.json"):
    """
    מייצא את כל החבילות מה-DB לקובץ JSON.
    """
    repo = PackageRepository(db)
    packages = repo.get_all()

    data = [
        {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "images": p.images  # מערך של כתובות URL
        }
        for p in packages
    ]

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Exported {len(data)} packages to {filename}")
