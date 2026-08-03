import cv2
import numpy as np

from app.database.session import get_session
from app.models.track import Track


def generate_heatmap(frame_number):

    db = get_session()

    tracks = (
        db.query(Track)
        .filter(
            Track.frame_number == frame_number,
            Track.object_type == "person"
        )
        .all()
    )


    heatmap = np.zeros((1080,1920), dtype=np.float32)


    for person in tracks:

        center_x = int(
            (person.x1 + person.x2) / 2
        )

        center_y = int(
            (person.y1 + person.y2) / 2
        )


        if center_x < 1920 and center_y < 1080:

            heatmap[
                center_y,
                center_x
            ] += 1


    heatmap = cv2.GaussianBlur(
        heatmap,
        (51,51),
        0
    )


    heatmap = cv2.normalize(
        heatmap,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    )


    heatmap = np.uint8(heatmap)


    heatmap = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )


    cv2.imwrite(
        f"storage/heatmap_{frame_number}.jpg",
        heatmap
    )


    db.close()

    return f"heatmap_{frame_number}.jpg"