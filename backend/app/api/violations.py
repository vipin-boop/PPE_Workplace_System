from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Violation
from app.schemas import ViolationOut
import os

router = APIRouter(prefix="/api/violations", tags=["Violations"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[ViolationOut])
def get_all_violations(db: Session = Depends(get_db)):
    violations = db.query(Violation).order_by(Violation.timestamp.desc()).all()

    response = []
    for v in violations:
        filename = os.path.basename(v.image_path.replace("\\", "/"))

        response.append({
            "employee_id": v.employee_id,
            "violation_type": v.violation_type,
            "timestamp": v.timestamp,
            "image_path": f"/violations/{v.employee_id}/{filename}"
        })

    return response

#checking

from fastapi import HTTPException, Path

@router.delete("/{violation_id}")
def delete_violation(violation_id: int = Path(..., description="ID of the violation to delete"), db: Session = Depends(get_db)):
    violation = db.query(Violation).filter(Violation.id == violation_id).first()
    if not violation:
        raise HTTPException(status_code=404, detail="Violation not found")

    # Optional: delete image file from /violations folder
    if violation.image_path and os.path.exists(violation.image_path):
        try:
            os.remove(violation.image_path)
        except Exception as e:
            print(f"Failed to delete image: {e}")

    db.delete(violation)
    db.commit()
    return {"message": "Violation deleted successfully"}


@router.delete("/")
def delete_all_violations(db: Session = Depends(get_db)):
    violations = db.query(Violation).all()

    # Optional: delete all images
    for v in violations:
        if v.image_path and os.path.exists(v.image_path):
            try:
                os.remove(v.image_path)
            except Exception as e:
                print(f"Failed to delete image: {e}")

    db.query(Violation).delete()
    db.commit()
    return {"message": "All violations deleted successfully"}
