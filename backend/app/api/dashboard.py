from fastapi import APIRouter

from app.database.session import get_session
from app.models.track import Track
from app.models.crowd import CrowdDensity
from app.models.risk import RiskAnalysis


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)



@router.get("/")
def get_dashboard():

    db = get_session()

    try:

        people = (
            db.query(Track)
            .filter(
                Track.object_type == "person"
            )
            .count()
        )


        alerts = (
            db.query(RiskAnalysis)
            .count()
        )


        latest = (
            db.query(CrowdDensity)
            .order_by(
                CrowdDensity.frame_number.desc()
            )
            .first()
        )


        if latest:
            risk = latest.zone
        else:
            risk = "LOW"



        return {

            "people": people,

            "alerts": alerts,

            "risk": risk,

            "cameras": 1

        }


    finally:

        db.close()