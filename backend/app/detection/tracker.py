import math

class PersonTracker:
    def __init__(self, distance_threshold=50):
        self.objects = {}
        self.next_id = 1
        self.distance_threshold = distance_threshold

    def _centroid(self, bbox):
        x1, y1, x2, y2 = bbox
        return ((x1 + x2) // 2, (y1 + y2) // 2)

    def update(self, boxes):
        assignments = {}
        used = set()

        for box in boxes:
            centroid = self._centroid(box)
            best_id = None
            min_dist = float("inf")

            for pid, pc in self.objects.items():
                dist = math.dist(centroid, pc)
                if dist < min_dist and dist < self.distance_threshold:
                    best_id = pid
                    min_dist = dist

            if best_id is None:
                best_id = self.next_id
                self.next_id += 1

            self.objects[best_id] = centroid
            assignments[best_id] = box
            used.add(best_id)

        self.objects = {k: v for k, v in self.objects.items() if k in used}
        return assignments
