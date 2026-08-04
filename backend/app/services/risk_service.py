import math

from app.database.session import get_session
from app.models.track import Track
from app.models.risk import RiskAnalysis
from app.services.alert_service import check_and_create_alert


# Store previous frame positions for movement calculation
previous_positions = {}


def calculate_risk(frame_number):

    db = get_session()

    print("Calculating risk for frame:", frame_number)

    try:

        # Get only people from current frame
        tracks = (
            db.query(Track)
            .filter(
                Track.frame_number == frame_number,
                Track.object_type == "person"
            )
            .all()
        )


        total_movement = 0

        current_positions = {}


        # Calculate movement
        for person in tracks:


            center_x = (
                person.x1 + person.x2
            ) / 2


            center_y = (
                person.y1 + person.y2
            ) / 2


            current_positions[person.track_id] = (
                center_x,
                center_y
            )


            # Compare with previous frame
            if person.track_id in previous_positions:


                old_x, old_y = previous_positions[
                    person.track_id
                ]


                movement = math.sqrt(
                    (center_x - old_x) ** 2 +
                    (center_y - old_y) ** 2
                )


                total_movement += movement



        # Update positions
        previous_positions.clear()

        previous_positions.update(
            current_positions
        )


        # Average movement
        movement_score = (
            total_movement /
            max(len(tracks), 1)
        )


        # Risk calculation
        # Number of people factor
        person_score = min(len(tracks) / 10, 1)


        # Movement factor
        movement_score_normalized = min(
            movement_score / 50,
            1
        )


        # Combined risk
        risk_score = (
            person_score * 0.5 +
            movement_score_normalized * 0.5
        )


        # Limit between 0-1
        risk_score = min(
            risk_score,
            1.0
        )


        # Risk level
        if risk_score < 0.3:

            level = "LOW"


        elif risk_score < 0.7:

            level = "MEDIUM"


        else:

            level = "HIGH"



        print(
            f"Frame {frame_number} | "
            f"Movement: {movement_score:.2f} | "
            f"Risk: {risk_score:.2f} | "
            f"Level: {level}"
        )


        # Save risk analysis

        result = RiskAnalysis(

            frame_number=frame_number,

            movement_score=movement_score,

            risk_score=risk_score,

            risk_level=level

        )


        db.add(result)



        # Create alert if required

        check_and_create_alert(

            db,

            frame_number,

            risk_score

        )



        db.commit()


        return level



    except Exception as e:

        db.rollback()

        print(
            "Risk calculation error:",
            e
        )

        raise



    finally:

        db.close()