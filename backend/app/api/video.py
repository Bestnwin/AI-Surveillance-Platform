from fastapi import APIRouter
from fastapi.responses import StreamingResponse

import cv2

from ultralytics import YOLO


router = APIRouter(
    prefix="/video",
    tags=["Video"]
)


model = YOLO("yolo11n.pt")


camera = cv2.VideoCapture(
    "storage/videos/test.mp4"
)



def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break


        results = model(frame)


        annotated = results[0].plot()


        ret, buffer = cv2.imencode(
            ".jpg",
            annotated
        )


        frame_bytes = buffer.tobytes()


        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + frame_bytes
            + b"\r\n"
        )



@router.get("/stream")
def video_stream():

    return StreamingResponse(
        generate_frames(),
        media_type=
        "multipart/x-mixed-replace; boundary=frame"
    )