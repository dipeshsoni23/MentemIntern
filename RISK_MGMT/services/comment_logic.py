from sqlalchemy.orm import Session
from model.comment_table import Comment
from model.activity_table import ActivityLog
from model.risk_table import Risk
from schemas.comment_schema import CommentCreate
from fastapi import HTTPException


def add_comment(db: Session, risk_id: int,
                data: CommentCreate, current_user: dict):

    # Check if risk exists
    risk = db.query(Risk).filter(Risk.id == risk_id).first()
    if not risk:
        raise HTTPException(
            status_code=404,
            detail="Risk does not exist"
        )

    # Create new comment
    new_comment = Comment(
        risk_id = risk_id,
        user_id = current_user["id"],
        comment = data.comment
    )
    db.add(new_comment)

    # Automatically create activity log
    log = ActivityLog(
        risk_id = risk_id,
        user_id = current_user["id"],
        action  = f"Comment added by {current_user['role']}"
    )
    db.add(log)

    db.commit()
    db.refresh(new_comment)
    return new_comment


def get_comments(db: Session, risk_id: int):

    # Check if risk exists
    risk = db.query(Risk).filter(Risk.id == risk_id).first()
    if not risk:
        raise HTTPException(
            status_code=404,
            detail="Risk does not exist"
        )

    # Return all comments for this risk
    return db.query(Comment).filter(Comment.risk_id == risk_id).all()


def get_activity_logs(db: Session, risk_id: int):

    # Check if risk exists
    risk = db.query(Risk).filter(Risk.id == risk_id).first()
    if not risk:
        raise HTTPException(
            status_code=404,
            detail="Risk does not exist"
        )

    # Return all activity logs for this risk
    return db.query(ActivityLog).filter(
        ActivityLog.risk_id == risk_id
    ).all()