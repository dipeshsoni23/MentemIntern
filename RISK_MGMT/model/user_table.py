from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database.db import Base


class User(Base):
    __tablename__ = "users"

    id       = Column(Integer, primary_key=True, index=True)
    name     = Column(String(100), nullable=False)
    email    = Column(String(100), nullable=False, unique=True)
    password = Column(String(255), nullable=False)



    role     = Column(String(50), nullable=False, default="Employee")

    
    # Relationships
    risks         = relationship("Risk", back_populates="assignee")
    comments      = relationship("Comment", back_populates="user")     
    activity_logs = relationship("ActivityLog", back_populates="user")