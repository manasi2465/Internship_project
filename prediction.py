from fastapi import APIRouter
from data import marks_data, fees_data, attendance_data, predictions

router = APIRouter()

@router.post("/students/{student_id}/predict")
def predict_student(student_id: int):

    marks = None
    for m in marks_data:
        if m["student_id"] == student_id:
            marks = m["marks"]

    fees = None
    for f in fees_data:
        if f["student_id"] == student_id:
            fees = f["status"]

    attendance = None
    for a in attendance_data:
        if a["student_id"] == student_id:
            attendance = a["attendance"]

    if marks is None or fees is None or attendance is None:
        return {"message": "Incomplete data"}

    if marks < 40 or fees == "pending" or attendance < 75:
        risk = "HIGH"
    else:
        risk = "LOW"

    result = {
        "student_id": student_id,
        "risk_level": risk
    }

    predictions.append(result)

    return {"message": "Prediction done", "data": result}

@router.get("/predictions")
def get_all_predictions():
    return predictions

@router.get("/students/high-risk")
def get_high_risk_students():
    high_risk = []

    for p in predictions:
        if p["risk_level"] == "HIGH":
            high_risk.append(p)

    return high_risk



@router.get("/predictions/{student_id}")
def get_prediction(student_id: int):
    for p in predictions:
        if p["student_id"] == student_id:
            return p
    return {"message": "Prediction not found"}


