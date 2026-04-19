from fastapi import APIRouter
from pydantic import BaseModel
from data import marks_data

router = APIRouter()

class Marks(BaseModel):
    student_id: int
    marks: int

@router.post("/marks")
def add_marks(data: Marks):
    marks_data.append(data.dict())
    return {"message": "Marks added", "data": data}

@router.get("/marks/{student_id}")
def get_marks(student_id: int):
    for record in marks_data:
        if record["student_id"] == student_id:
            return record
    return {"message": "Marks not found"}