import cv2
from ultralytics import YOLO

from app.trackers.centroid_tracker import CentroidTracker
from app.database.session import get_session
from app.models.track import Track
from app.models.crowd import CrowdAnalysis
from app.services.risk_service import calculate_risk


# Load YOLO model once
model = YOLO("yolo11n.pt")

# Create tracker once
tracker = CentroidTracker()


def process_video(video_path):
    db = get_session()

    cap = cv2.VideoCapture(video_path)

    frame_count = 0

    while True:
        success, frame = cap.read()

        if not success:
            break

        frame_count += 1

        # Process every 10th frame
        if frame_count % 10 != 0:
            continue

        results = model(frame)

        # Store detections of current frame
        detections = []

        # Store additional information for DB
        detection_data = []

        for result in results:
            for box in result.boxes:

                cls = int(box.cls[0])
                confidence = float(box.conf[0])

                x1, y1, x2, y2 = box.xyxy[0].tolist()

                # Save bounding box for tracker
                detections.append((x1, y1, x2, y2))

                # Save metadata

                

                detection_data.append({
                    "object_type": model.names[cls],
                    "confidence": confidence,
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2
                })

        # Update tracker
        tracked_objects = tracker.update(detections)
        
        
        # -------------------------
        # Crowd Analysis
        # -------------------------

        person_count = 0

        for obj in detection_data:
            if obj["object_type"] == "person":
                person_count += 1


        # Simple density calculation
        density_score = person_count / 50


        if density_score < 0.3:
            risk_level = "LOW"

        elif density_score < 0.7:
            risk_level = "MEDIUM"

        else:
            risk_level = "HIGH"



        crowd_record = CrowdAnalysis(
            frame_number=frame_count,
            person_count=person_count,
            density_score=density_score,
            risk_level=risk_level
        )

        db.add(crowd_record)

        risk = calculate_risk(frame_count)

        print(
            f"STAMPede Risk: {risk}"
        )



        print(
            f"People detected in frame {frame_count}: {len(tracked_objects)}"
        )

        print(f"\nFrame {frame_count}")

        # Save detections into database
        for i, (track_id, centroid) in enumerate(tracked_objects.items()):

            data = detection_data[i]


            detection = Track(
                track_id=track_id,   # <-- ADD THIS LINE
                frame_number=frame_count,
                object_type=data["object_type"],
                confidence=data["confidence"],
                x1=data["x1"],
                y1=data["y1"],
                x2=data["x2"],
                y2=data["y2"]
            )



            db.add(detection)

            print(
                f"Track ID {track_id} | "
                f"{data['object_type']} | "
                f"Confidence: {data['confidence']:.2f}"
            )

    db.commit()
    db.close()
    cap.release()