from fastapi import APIRouter

from app.services.heatmap_service import generate_heatmap


router = APIRouter()


@router.get("/heatmap/{frame_number}")
def heatmap(frame_number:int):

    image = generate_heatmap(frame_number)

    return {
        "heatmap": image
    }