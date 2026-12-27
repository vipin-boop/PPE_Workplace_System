import cv2
import time
import os
from datetime import datetime
from ultralytics import YOLO

from app.database import SessionLocal
from app.models import Violation
from app.config import VIOLATION_COOLDOWN
from app.detection.face_recognition import recognize_face

# ================== MODEL ==================
model = YOLO("weights/best.pt")

# ================== STORAGE ==================
VIOLATION_DIR = "violations"
os.makedirs(VIOLATION_DIR, exist_ok=True)

# ================== CACHES ==================
violation_cache = {}
face_cache = {}

# Prevent multiple webcam threads
monitoring_active = False


# ================== IOU FUNCTION ==================
def iou(boxA, boxB):

    xA = max(boxA[0], boxB[0])
    yA = max(boxA[1], boxB[1])
    xB = min(boxA[2], boxB[2])
    yB = min(boxA[3], boxB[3])

    interArea = max(0, xB - xA) * max(0, yB - yA)

    if interArea == 0:
        return 0.0

    boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
    boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])

    return interArea / float(boxAArea + boxBArea - interArea)


# ================== SAVE VIOLATION ==================
def save_violation(db, emp_id, pid, vtype, crop):

    ts = datetime.utcnow()

    emp_dir = os.path.join(VIOLATION_DIR, emp_id)
    os.makedirs(emp_dir, exist_ok=True)

    path = os.path.join(
        emp_dir,
        f"{vtype}_{ts.strftime('%Y%m%d_%H%M%S')}.jpg"
    )

    cv2.imwrite(path, crop)

    db.add(
        Violation(
            employee_id=emp_id,
            person_track_id=pid,
            violation_type=vtype,
            image_path=path,
            timestamp=ts
        )
    )

    db.commit()


# ================== START WEBCAM ==================
def start_webcam():

    global monitoring_active
    global face_cache
    global violation_cache

    # Prevent multiple webcam sessions
    if monitoring_active:
        print("Monitoring already running")
        return

    monitoring_active = True

    # Clear old caches
    face_cache.clear()
    violation_cache.clear()

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    db = SessionLocal()

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model.track(
            frame,
            tracker="bytetrack.yaml",
            persist=True,
            conf=0.25,
            verbose=False
        )

        if not results or not results[0].boxes:

            cv2.imshow("PPE Monitoring", frame)

            key = cv2.waitKey(1) & 0xFF

            if key in [27, ord("q")]:
                break

            continue

        persons = []
        ppes = []

        # ================== DETECTIONS ==================
        for box in results[0].boxes:

            cls = model.names[int(box.cls.item())].lower()

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            pid = -1

            if box.id is not None:
                pid = int(box.id.item())

            if cls == "person":
                persons.append((pid, (x1, y1, x2, y2)))

            elif cls in ["helmet", "mask", "vest"]:
                ppes.append((cls, (x1, y1, x2, y2)))

        # ================== PROCESS PERSON ==================
        for pid, pbox in persons:

            px1, py1, px2, py2 = pbox

            person_crop = frame[py1:py2, px1:px2]

            # Skip empty crops
            if person_crop.size == 0:
                continue

            # Re-recognize unknown persons
            if pid not in face_cache or face_cache[pid] == "Unknown":
                face_cache[pid] = recognize_face(person_crop)

            emp_id = face_cache[pid]

            # ================== PPE STATUS ==================
            status = {
                "helmet": False,
                "mask": False,
                "vest": False
            }

            # ================== MATCH PPE ==================
            for ppe_cls, ppe_box in ppes:

                if iou(pbox, ppe_box) > 0.15:
                    status[ppe_cls] = True

            # ================== VIOLATIONS ==================
            violations = {
                "Helmet": not status["helmet"],
                "Mask": not status["mask"],
                "Vest": not status["vest"]
            }

            color = (0, 255, 0)

            if any(violations.values()):
                color = (0, 0, 255)

            cv2.rectangle(
                frame,
                (px1, py1),
                (px2, py2),
                color,
                2
            )

            cv2.putText(
                frame,
                emp_id,
                (px1, py1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                color,
                2
            )

            violation_cache.setdefault(pid, {})

            now = time.time()

            # ================== SAVE VIOLATIONS ==================
            for vtype, missing in violations.items():

                if not missing:
                    continue

                last = violation_cache[pid].get(vtype, 0)

                if now - last < VIOLATION_COOLDOWN:
                    continue

                save_violation(
                    db,
                    emp_id,
                    pid,
                    vtype,
                    person_crop
                )

                violation_cache[pid][vtype] = now

        # ================== SHOW WINDOW ==================
        cv2.imshow("PPE Monitoring", frame)

        key = cv2.waitKey(1) & 0xFF

        if key in [27, ord("q")]:
            break

    # ================== CLEANUP ==================
    monitoring_active = False

    cap.release()

    db.close()

    cv2.destroyAllWindows()