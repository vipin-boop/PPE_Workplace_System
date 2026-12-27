from datetime import datetime
from pydantic import BaseModel


class ViolationOut(BaseModel):
    
    employee_id: str
    violation_type: str
    timestamp: datetime
    image_path: str
    
    class Config:
        from_attributes = True