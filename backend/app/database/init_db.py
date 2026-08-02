from app.database.database import Base, engine

# Import all models
import app.models.camera
import app.models.video
import app.models.entity
import app.models.track

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")