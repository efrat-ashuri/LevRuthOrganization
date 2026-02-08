from typing import Optional
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
)
from sqlalchemy.orm import Session

from database import SessionLocal
from repositories.package_repository import PackageRepository
from services.image_upload import upload_image

router = APIRouter(
    prefix="/packages",
    tags=["Packages"]
)

# --- DB Dependency ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- GET ALL ---
@router.get("/")
def get_all_packages(db: Session = Depends(get_db)):
    repo = PackageRepository(db)
    return repo.get_all()

# --- GET ONE ---
@router.get("/{package_id}")
def get_package(package_id: int, db: Session = Depends(get_db)):
    repo = PackageRepository(db)
    package = repo.get_by_id(package_id)

    if not package:
        raise HTTPException(status_code=404, detail="Package not found")
    return package

# --- POST ---
@router.post("/")
def create_package(
    name: str,
    description: str,
    image_url: str,
    db: Session = Depends(get_db),
):
    repo = PackageRepository(db)
    try:
        return repo.create(name, description, image_url)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --- PUT ---
@router.put("/{package_id}")
def update_package(
    package_id: int,
    name: str,
    description: str,
    image_url: str,
    db: Session = Depends(get_db),
):
    repo = PackageRepository(db)

    package = repo.get_by_id(package_id)
    if not package:
        raise HTTPException(status_code=404, detail="Package not found")

    try:
        updated_package = repo.update(
            package_id,
            name,
            description,
            image_url
        )
        return {
            "message": "Updated successfully",
            "package": updated_package,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# --- DELETE ---
@router.delete("/{package_id}")
def delete_package(package_id: int, db: Session = Depends(get_db)):
    repo = PackageRepository(db)

    success = repo.delete(package_id)
    if not success:
        raise HTTPException(status_code=404, detail="Package not found")

    return {"message": f"Package {package_id} deleted"}
