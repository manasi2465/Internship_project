from fastapi import APIRouter
from pydantic import BaseModel
from data import attendance_data

router = APIRouter()

class Attendance(BaseModel):
    student_id: int
    attendance: int

@router.post("/attendance")
def add_attendance(data: Attendance):
    attendance_data.append(data.dict())
    return {"message": "Attendance added", "data": data}

@router.get("/attendance/{student_id}")
def get_attendance(student_id: int):
    for record in attendance_data:
        if record["student_id"] == student_id:
            return record
    return {"message": "Attendance not found"}