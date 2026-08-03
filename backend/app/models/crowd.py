from sqlalchemy import Column, Integer, Float, String
from app.database.database import Base


class CrowdAnalysis(Base):

    __tablename__ = "crowd_analysis"

    id = Column(Integer, primary_key=True)

    frame_number = Column(Integer, nullable=False)

    person_count = Column(Integer, nullable=False)

    density_score = Column(Float)

    risk_level = Column(String)