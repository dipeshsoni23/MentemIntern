from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database.db import Base
from datetime import datetime


class Risk(Base):
    __tablename__ = "risks"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority    = Column(String(50), nullable=True, default="Medium")
    status      = Column(String(50), nullable=True, default="Open")
    category    = Column(String(50), nullable=True, default="Other")
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_by  = Column(String(100), nullable=True)
    due_date    = Column(DateTime, nullable=True)
    created_at  = Column(DateTime, default=datetime.now)
    updated_at  = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    assignee      = relationship("User", back_populates="risks")
    comments      = relationship("Comment", back_populates="risk")     
    activity_logs = relationship("ActivityLog", back_populates="risk")  
    
    