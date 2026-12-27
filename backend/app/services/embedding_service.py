# backend/app/services/embedding_service.py

import cv2
import pickle
import numpy as np
from pathlib import Path
from tqdm import tqdm
from insightface.app import FaceAnalysis


def generate_embeddings():
    print("Generating ArcFace embeddings...")

    PROJECT_ROOT = Path(__file__).resolve().parents[3]
    DATASET_DIR = PROJECT_ROOT / "dataset" / "faces"
    OUTPUT_FILE = PROJECT_ROOT / "backend" / "app" / "detection" / "embeddings.pkl"

    # Use CPU
    app = FaceAnalysis(name="buffalo_l")
    app.prepare(ctx_id=-1, det_size=(640, 640))

    embeddings_db = {}

    for emp_folder in DATASET_DIR.iterdir():
        if not emp_folder.is_dir():
            continue

        emp_id = emp_folder.name
        emp_embeddings = []

        for img_path in tqdm(list(emp_folder.glob("*.jpg")), desc=emp_id):
            img = cv2.imread(str(img_path))

            if img is None:
                continue

            # Detect face
            faces = app.get(img)

            if len(faces) == 0:
                print(f"No face detected in {img_path.name}")
                continue

            # Take largest face
            face = max(faces, key=lambda f: (f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1]))

            embedding = face.embedding

            # Normalize embedding
            embedding = embedding / np.linalg.norm(embedding)

            emp_embeddings.append(embedding)

        if len(emp_embeddings) > 0:
            # Average embeddings
            mean_embedding = np.mean(emp_embeddings, axis=0)

            # Normalize final embedding
            mean_embedding = mean_embedding / np.linalg.norm(mean_embedding)

            embeddings_db[emp_id] = mean_embedding.astype(np.float32)

            print(f"Saved embedding for {emp_id}")

    print(f"\nTotal employees encoded: {len(embeddings_db)}")

    # Save embeddings
    with open(OUTPUT_FILE, "wb") as f:
        pickle.dump(embeddings_db, f)

    print(f"Embeddings saved successfully at:\n{OUTPUT_FILE}")


if __name__ == "__main__":
    generate_embeddings()