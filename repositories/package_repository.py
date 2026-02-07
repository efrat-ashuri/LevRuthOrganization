from sqlalchemy.orm import Session
from models.package import Package

class PackageRepository:
    def __init__(self, db: Session):
        self.db = db

    # קבלת כל החבילות
    def get_all(self):
        return self.db.query(Package).all()

    # קבלת חבילה לפי ID
    def get_by_id(self, package_id: int):
        return self.db.query(Package).filter(Package.id == package_id).first()

    # יצירת חבילה
    def create(self, name: str, description: str):
        new_package = Package(name=name, description=description)
        self.db.add(new_package)
        self.db.commit()
        self.db.refresh(new_package)
        return new_package

    # עדכון חבילה
    def update(self, package_id: int, name: str, description: str):
        package = self.get_by_id(package_id)
        if package:
            package.name = name
            package.description = description
            self.db.commit()
            self.db.refresh(package)
        return package

    # מחיקת חבילה
    def delete(self, package_id: int):
        package = self.get_by_id(package_id)
        if package:
            self.db.delete(package)
            self.db.commit()
            return True
        return False