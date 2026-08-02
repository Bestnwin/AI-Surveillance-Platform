from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database.database import Base

class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String, nullable=False)

    camera_id = Column(Integer, ForeignKey("cameras.id"))

    duration = Column(Float)

    status = Column(String, default="uploaded")