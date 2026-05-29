from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from services.dashboard_logic import get_dashboard
from auth.auth_bearer import get_current_user
from auth.role_checker import manager_or_admin


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


# Only Manager and Admin can see dashboard
@router.get("/")
def get_dashboard_api(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    manager_or_admin(current_user)
    return get_dashboard(db)