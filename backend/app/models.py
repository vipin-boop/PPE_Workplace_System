from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password = Column(String)
    role = Column(String)  # admin / officer


class Violation(Base):
    __tablename__ = "violations"

    id = Column(Integer, primary_key=True)
    employee_id = Column(String)
    person_track_id = Column(Integer)
    violation_type = Column(String)
    image_path = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
