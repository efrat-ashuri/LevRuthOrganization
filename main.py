from dotenv import load_dotenv
import os

# 1. טוען את הערכים מהקובץ .env
load_dotenv()

# 2. בדיקה (אופציונלי)
print("CLOUDINARY_NAME:", os.getenv("CLOUDINARY_NAME"))
print("CLOUDINARY_KEY:", os.getenv("CLOUDINARY_KEY"))
print("CLOUDINARY_SECRET:", os.getenv("CLOUDINARY_SECRET"))

# 3. חיבור ל-Cloudinary
import cloudinary
import cloudinary.uploader

cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_NAME"),
    api_key=os.getenv("CLOUDINARY_KEY"),
    api_secret=os.getenv("CLOUDINARY_SECRET")
)

# עכשיו כל השאר נשאר כמו שהיה
import database
from models.package import Package
from routers import package_router, response_router, donate_router
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# יצירת הטבלאות בבסיס הנתונים
database.Base.metadata.create_all(bind=database.engine)

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# חיבור ראוטרים
app.include_router(package_router.router)
app.include_router(response_router.router)
app.include_router(donate_router.router)

@app.get("/")
def home():
    return {"message": "Success! השרת רץ והראוטרים מחוברים!"}
