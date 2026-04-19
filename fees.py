from fastapi import APIRouter
from pydantic import BaseModel
from data import fees_data

router = APIRouter()

class Fees(BaseModel):
    student_id: int
    status: str

@router.post("/fees")
def add_fees(data: Fees):
    fees_data.append(data.dict())
    return {"message": "Fees added", "data": data}

@router.get("/fees/{student_id}")
def get_fees(student_id: int):
    for record in fees_data:
        if record["student_id"] == student_id:
            return record
    return {"message": "Fees not found"}