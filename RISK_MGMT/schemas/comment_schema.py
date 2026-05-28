from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# What user sends when adding a comment
class CommentCreate(BaseModel):
    comment: str


# What user receives in response
class CommentResponse(BaseModel):
    id         : int
    risk_id    : int
    user_id    : int
    comment    : str
    created_at : datetime

    class Config:
        from_attributes = True


# Activity log response
class ActivityResponse(BaseModel):
    id         : int
    risk_id    : int
    user_id    : int
    action     : str
    created_at : datetime

    class Config:
        from_attributes = True