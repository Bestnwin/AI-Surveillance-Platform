import math


class CentroidTracker:
    def __init__(self, max_distance=50):
        self.next_object_id = 1
        self.objects = {}
        self.max_distance = max_distance

    def _centroid(self, box):
        x1, y1, x2, y2 = box
        return ((x1 + x2) / 2, (y1 + y2) / 2)

    def update(self, detections):
        updated_objects = {}

        for detection in detections:
            centroid = self._centroid(detection)

            matched_id = None
            min_distance = float("inf")

            for object_id, old_centroid in self.objects.items():
                distance = math.dist(centroid, old_centroid)

                if distance < self.max_distance and distance < min_distance:
                    matched_id = object_id
                    min_distance = distance

            if matched_id is None:
                matched_id = self.next_object_id
                self.next_object_id += 1

            updated_objects[matched_id] = centroid

        self.objects = updated_objects

        return updated_objects