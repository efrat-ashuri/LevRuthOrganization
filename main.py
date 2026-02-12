from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os

# טוען משתני סביבה
load_dotenv()

# ראוטרים
from routers import admin_router, package_router, response_router, donate_router

from database import Base, engine
# יצירת טבלאות בבסיס הנתונים
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# חיבור ראוטרים
app.include_router(package_router.router)
app.include_router(response_router.router)
app.include_router(donate_router.router)
app.include_router(admin_router.router)

@app.get("/")
def home():
    return {"message": "Success! השרת רץ והראוטרים מחוברים!"}
