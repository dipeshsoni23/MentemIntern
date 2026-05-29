from pydantic import BaseModel
from typing import Optional
from datetime import datetime

#what user send
class RiskCreate(BaseModel):
    title :str
    description : Optional[str] = None
    priority    : Optional[str] = "Medium"
    status      : Optional[str] = "Open"
    category    : Optional[str] = "Other"
    assigned_to : Optional[int] = None
    created_by  : str
    due_date    : Optional[datetime] = None



#update risk
class RiskUpdate(BaseModel):
    title       : Optional[str] = None
    description : Optional[str] = None
    priority    : Optional[str] = None
    status      : Optional[str] = None
    category    : Optional[str] = None
    assigned_to : Optional[int] = None
    due_date    : Optional[datetime] = None
    

#what user recieve as response
class RiskResponse(BaseModel):
    id          : int
    title       : str
    description : Optional[str]
    priority    : Optional[str]
    status      : Optional[str]
    category    : Optional[str]
    assigned_to : Optional[int]
    created_by  : str
    due_date    : Optional[datetime]
    created_at  : datetime
    updated_at  : datetime
    
    
    class Config:
        from_attributes = True

class RiskStatusUpdate(BaseModel):
    
    status: str
    
    
# For assigning a risk to a user
class RiskAssign(BaseModel):
    user_id: int
