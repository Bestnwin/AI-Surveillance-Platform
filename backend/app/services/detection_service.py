import cv2
from ultralytics import YOLO

from app.database.session import get_session
from app.models.track import Track

model = YOLO("yolo11n.pt")


def process_video(video_path):
    db = get_session()  # Open one database session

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

        for result in results:
            for box in result.boxes:

                cls = int(box.cls[0])
                confidence = float(box.conf[0])

                x1, y1, x2, y2 = box.xyxy[0].tolist()

                detection = Track(
                    frame_number=frame_count,
                    object_type=model.names[cls],
                    confidence=confidence,
                    x1=x1,
                    y1=y1,
                    x2=x2,
                    y2=y2
                )

                db.add(detection)

                print(f"Saved {model.names[cls]} Frame {frame_count}")

    db.commit()
    db.close()
    cap.release()