# backend/app/services/capture_service.py

import cv2
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATASET_DIR = PROJECT_ROOT / "dataset" / "faces"

CAPTURE_COUNTS = {
    "normal": 10,
    "helmet": 6,
    "mask": 6,
    "side": 6,
    "lighting": 6
}

def create_employee_folder(emp_id):
    emp_path = DATASET_DIR / emp_id
    emp_path.mkdir(parents=True, exist_ok=True)
    return emp_path

def capture_employee_faces(emp_id):
    emp_folder = create_employee_folder(emp_id)

    cap = cv2.VideoCapture(0)

    for category, count in CAPTURE_COUNTS.items():
        captured = 0

        while captured < count:
            ret, frame = cap.read()
            if not ret:
                break

            cv2.imshow("Capture Faces", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == 32:
                img_name = f"{category}_{captured+1}.jpg"
                cv2.imwrite(str(emp_folder / img_name), frame)
                captured += 1

        cv2.destroyAllWindows()

    cap.release()