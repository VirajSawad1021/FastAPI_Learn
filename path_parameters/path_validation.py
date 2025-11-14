from fastapi import FastAPI,Path
import json

app = FastAPI()

def load_data():
    # Function to load initial data or configurations
    with open("students.json", 'r') as file:
        data = json.load(file)
    return data

@app.get("/")
def read_root():
    return {"message": "Student Management API"}

@app.get("/about")
def about():
    return {"message": "This is about the students management API"}

@app.get("/view")
def view_students():
    data = load_data()
    return data

#path parameter to get specific student by id
@app.get("/view/{student_id}")
def view_student(student_id: int):
    data = load_data() #load all data
    students = data["students"]  # Access the students array
    student = next((stu for stu in students if stu["id"] == student_id), None)
    if student:
        return student
    return {"error": "Student not found"}


#Path() is is used for validation and metadata in api endpoints (Title, Description, gt, lt, ge, le, etc,Max_length, min_length, regex)
#path parameter with  validation
@app.get("/view/validate/{student_id}")
def view_student(student_id: int = Path(..., title="The ID of the student in DB", description="The ID must be between 1 and 1000", example=42, gt=0, lt=1001)):
    data = load_data() #load all data
    students = data["students"]  # Access the students array
    student = next((stu for stu in students if stu["id"] == student_id), None)
    if student:
        return student
    return {"error": "Student not found"}