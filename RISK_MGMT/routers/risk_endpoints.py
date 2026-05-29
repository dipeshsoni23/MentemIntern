from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from database.db import get_db
from schemas.risk_validation import (RiskCreate, RiskUpdate,
                                      RiskResponse, RiskStatusUpdate,
                                      RiskAssign)
from auth.auth_bearer import get_current_user
from auth.role_checker import admin, manager_or_admin, all_roles
from services.risk_logic import (create_risk, get_all_risks, get_risk_by_id,
                                  update_risk, delete_risk, update_risk_status,
                                  assign_risk, get_my_risks, get_filtered_risks,
                                  search_risks)

router = APIRouter(
    prefix="/risks",
    tags=["Risks"]
)


# Only Admin and Manager can create a risk
@router.post("/", response_model=RiskResponse)
def create_risk_api(
    data: RiskCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    manager_or_admin(current_user)
    return create_risk(db, data)


# Get all risks with optional filters
@router.get("/", response_model=List[RiskResponse])
def get_all_risks_api(
    status: Optional[str] = None,       # Filter by status
    priority: Optional[str] = None,     # Filter by priority
    assigned_to: Optional[int] = None,  # Filter by user ID
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    all_roles(current_user)
    return get_filtered_risks(db, status, priority, assigned_to)


# Get only my assigned risks
@router.get("/my-risks", response_model=List[RiskResponse])
def get_my_risks_api(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    all_roles(current_user)
    return get_my_risks(db, current_user)

#search 
@router.get("/search", response_model=List[RiskResponse])
def search_risks_api(
    title      : Optional[str] = None,
    status     : Optional[str] = None,
    priority   : Optional[str] = None,
    assigned_to: Optional[int] = None,
    skip       : int = 0,
    limit      : int = 10,
    db         : Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    all_roles(current_user)
    return search_risks(db, title, status, priority, assigned_to, skip, limit)



# Get single risk by ID
@router.get("/{risk_id}", response_model=RiskResponse)
def get_risk_api(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    all_roles(current_user)
    return get_risk_by_id(db, risk_id)


# All roles can update a risk
@router.put("/{risk_id}", response_model=RiskResponse)
def update_risk_api(
    risk_id: int,
    data: RiskUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    all_roles(current_user)
    return update_risk(db, risk_id, data)


# Only Admin can delete a risk
@router.delete("/{risk_id}")
def delete_risk_api(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    admin(current_user)
    return delete_risk(db, risk_id)


# Update risk status with workflow rules
@router.patch("/{risk_id}/status", response_model=RiskResponse)
def update_status_api(
    risk_id: int,
    data: RiskStatusUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return update_risk_status(db, risk_id, data.status, current_user)


# Only Manager and Admin can assign a risk
@router.patch("/{risk_id}/assign", response_model=RiskResponse)
def assign_risk_api(
    risk_id: int,
    data: RiskAssign,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return assign_risk(db, risk_id, data.user_id, current_user)

