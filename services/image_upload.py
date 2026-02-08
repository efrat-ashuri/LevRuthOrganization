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
            detail="Only JPG, PNG or WEBP images are allowed"
        )

    try:
        # העלאת הקובץ ל-Cloudinary
        result = cloudinary.uploader.upload(
            file.file,  # כאן אנו שולחים את ה-stream של הקובץ
            folder="packages",
            resource_type="image"
        )
        return result["secure_url"]

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Image upload failed"
        )
