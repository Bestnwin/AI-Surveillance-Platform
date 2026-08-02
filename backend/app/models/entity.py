from sqlalchemy import Column, Integer, String
from app.database.database import Base

class Entity(Base):
    __tablename__ = "entities"

    id = Column(Integer, primary_key=True, index=True)

    entity_type = Column(String)

    reid_id = Column(String)