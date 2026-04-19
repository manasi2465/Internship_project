from fastapi import APIRouter
from pydantic import BaseModel
from data import students, student_id_counter

router = APIRouter()

class Student(BaseModel):
    name: str
    attendance: int
    marks: int

@router.post("/students")
def add_student(student: Student):
    global student_id_counter

    student_dict = student.dict()
    student_dict["id"] = student_id_counter

    students.append(student_dict)
    student_id_counter += 1

    return {"message": "Student added", "data": student_dict}

@router.get("/students")
def get_students():
    return students

@router.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"message": "Student not found"}

@router.put("/students/{student_id}")
def update_student(student_id: int, updated_data: Student):
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_data.name
            student["attendance"] = updated_data.attendance
            student["marks"] = updated_data.marks

            return {"message": "Student updated", "data": student}

    return {"message": "Student not found"}