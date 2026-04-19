from fastapi import APIRouter
import data

router = APIRouter()

# -----------------------------
# Assign Counsellor
# -----------------------------
@router.post("/assign-counsellor")
def assign_counsellor(student_id: int, counsellor: str):
    
    record = {
        "student_id": student_id,
        "counsellor": counsellor
    }

    data.counsellor_assignments.append(record)

    return {"message": "Counsellor assigned", "data": record}


# -----------------------------
# Add Counselling Notes
# -----------------------------
@router.post("/counselling")
def add_notes(student_id: int, notes: str):
    
    record = {
        "student_id": student_id,
        "notes": notes
    }

    data.counselling_notes.append(record)

    return {"message": "Notes added", "data": record}


# -----------------------------
# Get Counselling History
# -----------------------------
@router.get("/counselling/{student_id}")
def get_notes(student_id: int):

    result = []

    for note in data.counselling_notes:
        if note["student_id"] == student_id:
            result.append(note)

    return result