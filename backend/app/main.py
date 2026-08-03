from fastapi import FastAPI

from app.api.upload import router as upload_router
from app.database.database import Base, engine
from app.api import heatmap
# Import all models so SQLAlchemy knows about them
from app.models.track import Track

from app.api import risk


# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Surveillance Platform",
    version="1.0.0"
)
app.include_router(heatmap.router)
app.include_router(upload_router)

app.include_router(risk.router)

@app.get("/")
def home():
    return {
        "message": "AI Surveillance Backend Running"
    }