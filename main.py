from fastapi import FastAPI
import student
import marks
import fees
import attendance
import prediction
from counselling import router as counselling_router

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

app.include_router(student.router)
app.include_router(marks.router)
app.include_router(fees.router)
app.include_router(attendance.router)
app.include_router(prediction.router)
app.include_router(counselling_router)