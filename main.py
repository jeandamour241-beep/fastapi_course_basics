from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

students = {
    1: {
        "name": "Tuyisenge",
        "age": 21,
        "schools": ["Kigeme-A", "Saint famille", "Kimihurura", "AUCA"]
    },
    2: {
        "name": "Alice",
        "age": 19,
        "schools": ["Nyanza", "Saint famille", "Kimihurura", "APADE"]
    },
    3: {
        "name": "grace",
        "age": 20,
        "schools": ["Kigeme-A", "Saint famille", "Kimihurura", "AUCA"]
    },
    
}

class Student(BaseModel):
    name: str
    age: int
    schools: list

@app.get("/")
def my_first_app():
    return {"greeting": "Hello world"}

@app.get("/get-student/{student_id}")
def get_student(student_id: int, response: Response):
    student = students[student_id]
    if not student:
        response.status_code == 404
    return student

@app.get("/get-student")
def get_std_by_name(name: str):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]

    return {"name not found"}

@app.post("/add-student/{student_id}", status_code=status.HTTP_201_CREATED)
def add_student(student_id: int, student: Student):
    if student_id in students:
        return {"Student exist."}

    students[student_id] = student

    return students

