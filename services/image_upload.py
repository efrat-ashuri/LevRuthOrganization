import os
import cloudinary
import cloudinary.uploader
from fastapi import UploadFile, HTTPException

# קונפיגורציה דרך משתני סביבה
cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_NAME"),
    api_key=os.getenv("CLOUDINARY_KEY"),
    api_secret=os.getenv("CLOUDINARY_SECRET"),
)

ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

def upload_image(file: UploadFile) -> str:
    """
    מקבל UploadFile מ-FastAPI
    מעלה את הקובץ ל-Cloudinary
    מחזיר URL מאובטח
    """

    # בדיקת סוג קובץ
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Only JPG, PNG or WEBP images are allowed, got {file.content_type}"
        )

    # בדיקת גודל קובץ
    file.file.seek(0, os.SEEK_END)
    size = file.file.tell()
    file.file.seek(0)
    if size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large: {size} bytes. Max is {MAX_FILE_SIZE} bytes."
        )

    try:
        result = cloudinary.uploader.upload(
            file.file,
            folder="packages",
            resource_type="image"
        )
        return result.get("secure_url")
    except Exception as e:
        # כאן נציג את ההודעה המלאה מה-cloudinary
        raise HTTPException(
            status_code=500,
            detail=f"Image upload failed: {str(e)}"
        )
