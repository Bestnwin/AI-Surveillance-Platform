import math

from app.database.session import get_session
from app.models.track import Track
from app.models.risk import RiskAnalysis



previous_positions = {}



def calculate_risk(frame_number):

    db = get_session()


    tracks = (
        db.query(Track)
        .filter(
            Track.frame_number == frame_number,
            Track.object_type=="person"
        )
        .all()
    )


    total_movement = 0


    current_positions = {}


    for person in tracks:


        center_x = (
            person.x1 + person.x2
        ) / 2


        center_y = (
            person.y1 + person.y2
        ) / 2



        current_positions[
            person.track_id
        ] = (
            center_x,
            center_y
        )


        if person.track_id in previous_positions:


            old_x, old_y = previous_positions[
                person.track_id
            ]


            movement = math.sqrt(
                (center_x-old_x)**2 +
                (center_y-old_y)**2
            )


            total_movement += movement



    previous_positions.clear()
    previous_positions.update(
        current_positions
    )


    movement_score = total_movement / max(
        len(tracks),
        1
    )


    # Simple risk calculation

    risk_score = movement_score / 100


    if risk_score < 0.3:

        level="LOW"


    elif risk_score < 0.7:

        level="MEDIUM"


    else:

        level="HIGH"



    result = RiskAnalysis(

        frame_number=frame_number,

        movement_score=movement_score,

        risk_score=risk_score,

        risk_level=level

    )


    db.add(result)

    db.commit()

    db.close()


    return level