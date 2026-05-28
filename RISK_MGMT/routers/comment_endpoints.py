from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database.db import get_db
from schemas.comment_schema import CommentCreate, CommentResponse, ActivityResponse
from services.comment_logic import add_comment, get_comments, get_activity_logs
from auth.auth_bearer import get_current_user


router = APIRouter(
    prefix="/risks",
    tags=["Comments & Activity"]
)


# Add a comment to a risk
@router.post("/{risk_id}/comments", response_model=CommentResponse)
def add_comment_api(
    risk_id: int,
    data: CommentCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return add_comment(db, risk_id, data, current_user)


# Get all comments for a risk
@router.get("/{risk_id}/comments", response_model=List[CommentResponse])
def get_comments_api(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return get_comments(db, risk_id)


# Get all activity logs for a risk
@router.get("/{risk_id}/activity", response_model=List[ActivityResponse])
def get_activity_api(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return get_activity_logs(db, risk_id)