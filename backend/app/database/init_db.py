from app.database.database import Base, engine


from app.models.track import Track
from app.models.crowd import CrowdDensity
from app.services.crowd_service import calculate_density

import app.models.camera
import app.models.video
import app.models.entity

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")