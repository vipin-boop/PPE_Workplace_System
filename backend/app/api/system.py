from fastapi import APIRouter
import threading
from app.detection.webcam_stream import start_webcam
from app.services.capture_service import capture_employee_faces
from app.services.embedding_service import generate_embeddings

router = APIRouter(prefix="/system", tags=["System"])

# Start PPE Monitoring
@router.post("/start-monitoring")
def start_monitoring():
    thread = threading.Thread(target=start_webcam)
    thread.start()
    return {"message": "Monitoring started"}

# Capture Faces
@router.post("/capture/{emp_id}")
def capture_faces(emp_id: str):
    thread = threading.Thread(target=capture_employee_faces, args=(emp_id,))
    thread.start()
    return {"message": f"Capturing faces for {emp_id}"}

# Generate Embeddings
@router.post("/generate-embeddings")
def generate():
    thread = threading.Thread(target=generate_embeddings)
    thread.start()
    return {"message": "Embeddings generation started"}