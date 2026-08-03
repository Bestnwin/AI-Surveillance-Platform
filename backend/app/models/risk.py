from sqlalchemy import Column, Integer, Float, String

from app.database.database import Base


class RiskAnalysis(Base):

    __tablename__ = "risk_analysis"


    id = Column(
        Integer,
        primary_key=True
    )


    frame_number = Column(
        Integer,
        nullable=False
    )


    movement_score = Column(
        Float
    )


    density_score = Column(
        Float
    )


    risk_score = Column(
        Float
    )


    risk_level = Column(
        String
    )