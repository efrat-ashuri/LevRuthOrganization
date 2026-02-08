from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# החלף את הפרטים בפרטים של ה-PostgreSQL שלך
# מבנה: postgresql://[user]:[password]@[host]:[port]/[db_name]
# שימי לב לשינוי בתחילת המחרוזת: postgresql+pg8000
SQLALCHEMY_DATABASE_URL = "postgresql+pg8000://postgres:1234@localhost:5432/my_project_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# פונקציה לקבלת גישה למסד הנתונים (שימושי ל-Services/Routers)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


    
