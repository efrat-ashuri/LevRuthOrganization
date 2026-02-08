from sqlalchemy.orm import Session
from models.donate import Donate

class DonateRepository:
    def __init__(self, db: Session):
        self.db = db

    # קבלת כל התרומות
    def get_all(self):
        return self.db.query(Donate).all()

    # קבלת תרומה לפי ID
    def get_by_id(self, donate_id: int):
        return self.db.query(Donate).filter(Donate.id == donate_id).first()

    # יצירת תרומה
    def create(self, name: str, email: str, amount: float, message: str = None):
        new_donate = Donate(
            name=name,
            email=email,
            amount=amount,
            message=message
        )
        self.db.add(new_donate)
        self.db.commit()
        self.db.refresh(new_donate)
        return new_donate

    # עדכון תרומה (למשל אחרי תשלום)
    def update_payment_status(
        self,
        donate_id: int,
        payment_status: str = None,
        transaction_id: str = None
    ):
        donate = self.get_by_id(donate_id)
        if not donate:
            return None

        if payment_status:
            donate.payment_status = payment_status
        if transaction_id:
            donate.transaction_id = transaction_id

        self.db.commit()
        self.db.refresh(donate)
        return donate
# פונקציה לעדכון פרטים אישיים
    def update_details(
            self,
            donate_id: int,
            name: str = None,
            email: str = None,
            message: str = None
    ):
        donate = self.get_by_id(donate_id)
        if not donate:
            return None

        if name:
            donate.name = name
        if email:
            donate.email = email
        if message:
            donate.message = message

        self.db.commit()
        self.db.refresh(donate)
        return donate

    # מחיקת תרומה
    def delete(self, donate_id: int):
        donate = self.get_by_id(donate_id)
        if not donate:
            return False

        self.db.delete(donate)
        self.db.commit()
        return True
