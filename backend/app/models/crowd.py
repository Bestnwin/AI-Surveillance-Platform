from sqlalchemy import Column, Integer, Float, String
from app.database.database import Base

class CrowdDensity(Base):
    __tablename__ = "crowd_density"

    id = Column(Integer, primary_key=True, index=True)

    frame_number = Column(Integer, nullable=False)

    person_count = Column(Integer, nullable=False)

    density_score = Column(Float, nullable=False)

    zone = Column(String, nullable=False)