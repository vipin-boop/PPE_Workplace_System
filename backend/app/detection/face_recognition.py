import pickle
import numpy as np
from pathlib import Path
from insightface.app import FaceAnalysis

# ================== PATH ==================
BASE_DIR = Path(__file__).resolve().parents[2]
EMB_PATH = BASE_DIR / "app" / "detection" / "embeddings.pkl"

# ================== ARC FACE ==================
face_app = FaceAnalysis(name="buffalo_l")
face_app.prepare(ctx_id=-1, det_size=(640, 640))


# ================== LOAD DATABASE ==================
def load_face_db():
    if not EMB_PATH.exists():
        return {}

    with open(EMB_PATH, "rb") as f:
        return pickle.load(f)


# ================== COSINE SIMILARITY ==================
def cosine_sim(a, b):
    return np.dot(a, b)


# ================== FACE RECOGNITION ==================
def recognize_face(face_img, threshold=0.45):

    # Reload embeddings every time
    FACE_DB = load_face_db()

    if len(FACE_DB) == 0:
        return "Unknown"

    faces = face_app.get(face_img)

    if not faces:
        return "Unknown"

    face = max(
        faces,
        key=lambda f: (f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1])
    )

    emb = face.embedding.astype(np.float32)

    # Normalize live embedding
    emb = emb / np.linalg.norm(emb)

    best_id = "Unknown"
    best_score = -1

    for emp_id, db_emb in FACE_DB.items():

        db_emb = db_emb / np.linalg.norm(db_emb)

        score = cosine_sim(emb, db_emb)

        if score > threshold and score > best_score:
            best_score = score
            best_id = emp_id

    return best_id