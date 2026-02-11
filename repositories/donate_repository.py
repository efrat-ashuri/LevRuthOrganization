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
    def create(
        self,
        name: str,
        email: str,
        amount: float,
        message: str = None,
        payment_method: str = None
    ):
        new_donate = Donate(
            name=name,
            email=email,
            amount=amount,
            message=message,
            payment_method=payment_method
        )
        self.db.add(new_donate)
        self.db.commit()
        self.db.refresh(new_donate)
        return new_donate

    # עדכון סטטוס תשלום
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

    # עדכון פרטים אישיים כולל שיטת תשלום
    def update_details(
        self,
        donate_id: int,
        name: str = None,
        email: str = None,
        message: str = None,
        payment_method: str = None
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
        if payment_method:
            donate.payment_method = payment_method

        self.db.commit()
        self.db.refresh(donate)
        return donate
