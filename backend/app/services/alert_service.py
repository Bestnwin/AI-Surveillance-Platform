from app.models.alert import Alert


def check_and_create_alert(db, frame_number, risk_score):

    print(
        "Checking alert:",
        risk_score
    )


    if risk_score >= 0.8:


        alert = Alert(

            camera_id="CAM_01",

            frame_number=frame_number,

            risk_score=risk_score,

            risk_level="HIGH",

            message="High crowd turbulence detected"

        )


        db.add(alert)



    elif risk_score >= 0.5:


        alert = Alert(

            camera_id="CAM_01",

            frame_number=frame_number,

            risk_score=risk_score,

            risk_level="MEDIUM",

            message="Increasing crowd density detected"

        )


        db.add(alert)