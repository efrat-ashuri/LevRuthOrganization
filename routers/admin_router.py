from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
import os
from auth_utils import create_jwt, admin_only

router = APIRouter(prefix="/admin", tags=["Admin"])

class AdminLoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def admin_login(data: AdminLoginRequest):
    admin_username = os.getenv("ADMIN_USERNAME", "admin")
    admin_password = os.getenv("ADMIN_PASSWORD", "1234")

    if data.username == admin_username and data.password == admin_password:
        token = create_jwt(username=admin_username, role="admin")
        return {"access_token": token, "token_type": "bearer"}

    raise HTTPException(status_code=401, detail="Invalid credentials")

# דוגמה לראוטר שמוגן למנהל בלבד
@router.get("/protected")
def protected_route(user=Depends(admin_only)):
    return {"message": f"Hello {user['username']}, you are admin!"}
