from fastapi import APIRouter

from app.database.session import get_session
from app.models.risk import RiskAnalysis


router = APIRouter()



@router.get("/risk")
def get_risk():

    db=get_session()

    data=db.query(
        RiskAnalysis
    ).all()

    db.close()

    return data