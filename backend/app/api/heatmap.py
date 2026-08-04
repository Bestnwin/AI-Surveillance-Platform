from fastapi import APIRouter
from fastapi.responses import FileResponse

from app.services.heatmap_service import generate_heatmap

router = APIRouter()


@router.get("/heatmap/{frame}")
def get_heatmap(frame: int):
    path = generate_heatmap(frame)
    return FileResponse(path)