from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
from repositories.response_repository import ResponseRepository
from auth_utils import get_current_user, admin_only

router = APIRouter(
    prefix="/responses",
    tags=["Responses"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- GET ALL ---
@router.get("/")
def get_all_responses(db: Session = Depends(get_db)):
    repo = ResponseRepository(db)
    return repo.get_all()

# --- GET ONE ---
@router.get("/{response_id}")
def get_response(response_id: int, db: Session = Depends(get_db)):
    repo = ResponseRepository(db)
    response = repo.get_by_id(response_id)
    if not response:
        raise HTTPException(status_code=404, detail="Response not found")
    return response

# --- POST (רק מנהל!) ---
@router.post("/")
def create_response(
    name: str,
    description: str,
    db: Session = Depends(get_db),
    user=Depends(admin_only)
):
    repo = ResponseRepository(db)
    try:
        return repo.create(name, description)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# --- PUT (רק מנהל) ---
@router.put("/{response_id}")
def update_response(
    response_id: int,
    name: str,
    description: str,
    db: Session = Depends(get_db),
    user=Depends(admin_only)
):
    repo = ResponseRepository(db)
    response = repo.get_by_id(response_id)
    if not response:
        raise HTTPException(status_code=404, detail="Response not found")
    try:
        updated_response = repo.update(response_id, name, description)
        return {"message": "Updated successfully", "response": updated_response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# --- DELETE (רק מנהל) ---
@router.delete("/{response_id}")
def delete_response(response_id: int, db: Session = Depends(get_db), user=Depends(admin_only)):
    repo = ResponseRepository(db)
    success = repo.delete(response_id)
    if not success:
        raise HTTPException(status_code=404, detail="Response not found")
    return {"message": f"Response {response_id} deleted"}
