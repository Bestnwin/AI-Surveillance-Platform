import cv2
from ultralytics import YOLO

from app.trackers.centroid_tracker import CentroidTracker
from app.database.session import get_session

from app.models.track import Track
from app.models.crowd import CrowdDensity

from app.services.risk_service import calculate_risk
from app.services.heatmap_service import generate_heatmap


# Load YOLO model
model = YOLO("yolo11n.pt")

# Initialize tracker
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

        detections = []
        detection_data = []

        # -----------------------------
        # YOLO Detection
        # -----------------------------
        for result in results:

            for box in result.boxes:

                cls = int(box.cls[0])
                confidence = float(box.conf[0])

                x1, y1, x2, y2 = box.xyxy[0].tolist()

                detections.append((x1, y1, x2, y2))

                detection_data.append({
                    "object_type": model.names[cls],
                    "confidence": confidence,
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2
                })

        # -----------------------------
        # Tracking
        # -----------------------------
        tracked_objects = tracker.update(detections)

        print(f"\n========== Frame {frame_count} ==========")

        person_count = 0

        # -----------------------------
        # Save Tracks
        # -----------------------------
        for i, (track_id, centroid) in enumerate(tracked_objects.items()):

            if i >= len(detection_data):
                break

            data = detection_data[i]

            if data["object_type"] == "person":
                person_count += 1

            track = Track(
                track_id=track_id,
                frame_number=frame_count,
                object_type=data["object_type"],
                confidence=data["confidence"],
                x1=data["x1"],
                y1=data["y1"],
                x2=data["x2"],
                y2=data["y2"]
            )

            db.add(track)

            print(
                f"Track {track_id} | "
                f"{data['object_type']} | "
                f"{data['confidence']:.2f}"
            )

        # Save tracks first
        db.commit()

        # -----------------------------
        # Crowd Density
        # -----------------------------
        density_score = min(person_count / 20.0, 1.0)

        if density_score < 0.30:
            zone = "SAFE"

        elif density_score < 0.70:
            zone = "CROWDED"

        else:
            zone = "DANGER"

        crowd = CrowdDensity(
            frame_number=frame_count,
            person_count=person_count,
            density_score=density_score,
            zone=zone
        )

        db.add(crowd)
        db.commit()

        print("--------------------------------")
        print("People:", person_count)
        print("Density:", density_score)
        print("Zone:", zone)
        print("--------------------------------")

        # -----------------------------
        # Risk Analysis
        # -----------------------------
        risk = calculate_risk(frame_count)

        print("Risk:", risk)

        # -----------------------------
        # Heatmap Generation
        # -----------------------------
        try:
            heatmap_path = generate_heatmap(frame_count)
            print("Heatmap saved:", heatmap_path)

        except Exception as e:
            print("Heatmap Error:", e)

    cap.release()
    db.close()

    print("\nVideo Processing Finished.")