from database import Base
from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

class Donate(Base):
    __tablename__ = "donates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    message = Column(String, nullable=True)
    payment_status = Column(String, default="pending")  # pending by default
    transaction_id = Column(String, nullable=True)      # יתמלא אחרי תשלום
    payment_method = Column(String, nullable=False, default="credit_card")
    created_at = Column(DateTime, default=datetime.utcnow)
