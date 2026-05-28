from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from schemas.user_validation import UserCreate,UserLogin,UserResponse
from services.user_logic import register_user, login_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# Register API
@router.post("/register", response_model=UserResponse)
def register(data: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, data)


# Login API
@router.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    return login_user(db, data)
