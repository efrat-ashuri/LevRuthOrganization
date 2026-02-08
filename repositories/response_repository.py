from sqlalchemy.orm import Session
from models.response import Response



class ResponseRepository:
    def __init__(self, db: Session):
        self.db = db

    # קבלת כל התגובות
    def get_all(self):
        return self.db.query(Response).all()

    # קבלת תגובה לפי ID
    def get_by_id(self, response_id: int):
        return self.db.query(Response).filter(Response.id == response_id).first()

    # יצירת תגובה
    def create(self, name: str, description: str):
        new_response = Response(
            name=name,
            description=description
        )
        self.db.add(new_response)
        self.db.commit()
        self.db.refresh(new_response)
        return new_response

    # עדכון תגובה
    def update(
        self,
        response_id: int,
        name: str,
        description: str
    ):
        response = self.get_by_id(response_id)
        if not response:
            return None

        response.name = name
        response.description = description

        self.db.commit()
        self.db.refresh(response)
        return response

    # מחיקת תגובה
    def delete(self, response_id: int):
        response = self.get_by_id(response_id)
        if not response:
            return False

        self.db.delete(response)
        self.db.commit()
        return True
