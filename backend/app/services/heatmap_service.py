import cv2
import numpy as np

from app.database.session import get_session
from app.models.track import Track


def generate_heatmap(frame_number, width=1280, height=720):

    db = get_session()

    tracks = (
        db.query(Track)
        .filter(Track.frame_number == frame_number)
        .all()
    )

    heatmap = np.zeros((height, width), dtype=np.float32)

    for track in tracks:

        x = int((track.x1 + track.x2) / 2)
        y = int((track.y1 + track.y2) / 2)

        if 0 <= x < width and 0 <= y < height:
            cv2.circle(
                heatmap,
                (x, y),
                35,
                1,
                -1
            )

    heatmap = cv2.GaussianBlur(
        heatmap,
        (61, 61),
        0
    )

    heatmap = cv2.normalize(
        heatmap,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    )

    heatmap = heatmap.astype(np.uint8)

    colored = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )

    output = f"storage/heatmap/frame_{frame_number}.png"

    saved = cv2.imwrite(output, colored)

    print("Saving to:", output)
    print("Saved:", saved)

    db.close()

    return output