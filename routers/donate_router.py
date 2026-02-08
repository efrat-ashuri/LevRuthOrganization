from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal
from repositories.donate_repository import DonateRepository

router = APIRouter(
    prefix="/donates",
    tags=["Donates"]
)

# --- DB Dependency ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ------------------------
# GET ALL
# ------------------------
@router.get("/")
def get_all_donates(db: Session = Depends(get_db)):
    repo = DonateRepository(db)
    return repo.get_all()

# ------------------------
# GET ONE
# ------------------------
@router.get("/{donate_id}")
def get_donate(donate_id: int, db: Session = Depends(get_db)):
    repo = DonateRepository(db)
    donate = repo.get_by_id(donate_id)

    if not donate:
        raise HTTPException(status_code=404, detail="Donate not found")

    return donate

# ------------------------
# POST  (יצירת תרומה)
# ------------------------
@router.post("/")
def create_donate(
    name: str,
    email: str,
    amount: float,
    message: Optional[str] = None,
    db: Session = Depends(get_db)
):
    repo = DonateRepository(db)

    try:
        return repo.create(name, email, amount, message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# =====================================================
# PUT – עדכון תשלום בלבד
# =====================================================
@router.put("/{donate_id}/payment")
def update_payment(
    donate_id: int,
    payment_status: str,
    transaction_id: Optional[str] = None,
    db: Session = Depends(get_db)
):
    repo = DonateRepository(db)

    updated = repo.update_payment_status(
        donate_id=donate_id,
        payment_status=payment_status,
        transaction_id=transaction_id
    )

    if not updated:
        raise HTTPException(status_code=404, detail="Donate not found")

    return {
        "message": "Payment updated successfully",
        "donate": updated
    }

# =====================================================
# PUT – עדכון פרטים אישיים
# =====================================================
@router.put("/{donate_id}/details")
def update_donate_details(
    donate_id: int,
    name: Optional[str] = None,
    email: Optional[str] = None,
    message: Optional[str] = None,
    db: Session = Depends(get_db)
):
    repo = DonateRepository(db)

    updated = repo.update_details(
        donate_id=donate_id,
        name=name,
        email=email,
        message=message
    )

    if not updated:
        raise HTTPException(status_code=404, detail="Donate not found")

    return {
        "message": "Donate details updated successfully",
        "donate": updated
    }

# ------------------------
# DELETE
# ------------------------
@router.delete("/{donate_id}")
def delete_donate(donate_id: int, db: Session = Depends(get_db)):
    repo = DonateRepository(db)

    success = repo.delete(donate_id)

    if not success:
        raise HTTPException(status_code=404, detail="Donate not found")

    return {"message": f"Donate {donate_id} deleted"}
