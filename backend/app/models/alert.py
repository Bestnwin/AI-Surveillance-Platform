from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime

from app.database.database import Base


class Alert(Base):

    __tablename__ = "risk_alerts"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    camera_id = Column(
        String,
        default="CAM_01"
    )


    frame_number = Column(
        Integer,
        nullable=False
    )


    risk_score = Column(
        Float,
        nullable=False
    )


    risk_level = Column(
        String,
        nullable=False
    )


    message = Column(
        String,
        nullable=False
    )


    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )