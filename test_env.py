from dotenv import load_dotenv
import os

# טוען את כל הערכים מהקובץ .env
load_dotenv()

# בדיקה: הדפסת הערכים
print("CLOUDINARY_NAME:", os.getenv("CLOUDINARY_NAME"))
print("CLOUDINARY_KEY:", os.getenv("CLOUDINARY_KEY"))
print("CLOUDINARY_SECRET:", os.getenv("CLOUDINARY_SECRET"))
