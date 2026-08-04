from fastapi import FastAPI

from app.database.database import Base, engine
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router
from app.api.heatmap import router as heatmap_router
from app.api.dashboard import router as dashboard_router
from app.api import risk
from app.api.video import router as video_router
# Import models so SQLAlchemy creates the tables
from app.models.track import Track
from app.models.crowd import CrowdDensity
from app.models.risk import RiskAnalysis

app = FastAPI(
    title="AI Surveillance Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Create database tables
Base.metadata.create_all(bind=engine)

# Register API routes
app.include_router(upload_router)
app.include_router(heatmap_router)
app.include_router(dashboard_router)
app.include_router(risk.router)
app.include_router(video_router)


@app.get("/")
def home():
    return {
        "message": "AI Surveillance Backend Running"
    }