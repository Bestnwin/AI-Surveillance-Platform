from sqlalchemy import Column, Integer, Float, String
from app.database.database import Base


class Track(Base):
    __tablename__ = "tracks"

    id = Column(Integer, primary_key=True, index=True)

    track_id = Column(Integer, nullable=False)

    frame_number = Column(Integer, nullable=False)

    object_type = Column(String, nullable=False)

    confidence = Column(Float)

    x1 = Column(Float)
    y1 = Column(Float)
    x2 = Column(Float)
    y2 = Column(Float)