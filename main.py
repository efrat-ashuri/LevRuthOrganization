from fastapi import FastAPI
import database
from models.package import Package
# 1. ייבוא הראוטר שיצרת בתיקיית routers
from routers import package_router
from routers import response_router
from routers import donate_router
app = FastAPI()

# יצירת הטבלאות בבסיס הנתונים
database.Base.metadata.create_all(bind=database.engine)

# 2. חיבור הראוטר לאפליקציית FastAPI
app.include_router(package_router.router)
app.include_router(response_router.router)
app.include_router(donate_router.router)
@app.get("/")
def home():
    return {"message": "Success! השרת רץ והראוטרים מחוברים!"}