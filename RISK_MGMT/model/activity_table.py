from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database.db import Base
from datetime import datetime


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id         = Column(Integer, primary_key=True, index=True)
    risk_id = Column(Integer, ForeignKey("risks.id", ondelete="CASCADE"), nullable=False)
    user_id    = Column(Integer, ForeignKey("users.id"), nullable=False)
    action     = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    # Relationship with risk and user
    risk = relationship("Risk", back_populates="activity_logs")
    user = relationship("User", back_populates="activity_logs")
    
    