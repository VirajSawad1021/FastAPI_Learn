from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Optional
import json

app = FastAPI()

# Pydantic models
class Student(BaseModel):
    id: int = Field(..., description="Unique student ID")
    name: str = Field(..., min_length=1, description="Student name")
    age: int = Field(..., ge=16, le=100, description="Student age (16-100)")
    email: str = Field(..., description="Student email address")
    gpa: float = Field(..., ge=0.0, le=4.0, description="GPA (0.0-4.0)")
    year: int = Field(..., ge=1, le=4, description="Academic year (1-4)")
    
    @computed_field
    @property
    def academic_status(self) -> str:
        if self.gpa >= 3.5:
            return "Excellent"
        elif self.gpa >= 3.0:
            return "Good"
        elif self.gpa >= 2.5:
            return "Average"
        else:
            return "Needs Improvement"
    
    @computed_field
    @property
    def classification(self) -> str:
        year_mapping = {
            1: "Freshman",
            2: "Sophomore", 
            3: "Junior",
            4: "Senior"
        }
        return year_mapping.get(self.year, "Unknown")

class StudentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, description="Student name")
    age: Optional[int] = Field(None, ge=16, le=100, description="Student age (16-100)")
    email: Optional[str] = Field(None, description="Student email address")
    gpa: Optional[float] = Field(None, ge=0.0, le=4.0, description="GPA (0.0-4.0)")
    year: Optional[int] = Field(None, ge=1, le=4, description="Academic year (1-4)")

# Helper functions
def load_data():
    try:
        with open("../students.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"students": []}
    except json.JSONDecodeError:
        return {"students": []}

def save_data(data):
    with open("../students.json", "w") as file:
        json.dump(data, file, indent=2)

# Routes
@app.get("/")
def read_root():
    return {"message": "Welcome to Student Management API"}

@app.get("/about")
def about():
    return {
        "app": "Student Management API",
        "version": "1.0.0",
        "description": "A FastAPI application for managing student records with full CRUD operations",
        "endpoints": {
            "GET /": "Welcome message",
            "GET /about": "API information",
            "GET /view": "View all students",
            "GET /student/{id}": "Get student by ID",
            "GET /sort": "Sort students by age, gpa, or year",
            "POST /create": "Create a new student",
            "PUT /update/{id}": "Update an existing student",
            "DELETE /delete/{id}": "Delete a student"
        }
    }

@app.get("/view")
def view_students():
    data = load_data()
    students = data.get("students", [])
    
    if not students:
        return {"message": "No students found", "students": []}
    
    return {"total_students": len(students), "students": students}

@app.get("/student/{student_id}")
def get_student(student_id: int):
    data = load_data()
    students = data.get("students", [])
    
    # find student by id
    student = next((s for s in students if s['id'] == student_id), None)
    
    if student:
        return student
    raise HTTPException(status_code=404, detail='Student not found')

@app.get('/sort')
def sort_students(sort_by: str = Query(..., description='Sort on the basis of age, gpa, or year'), 
                 order: str = Query('asc', description='sort in asc or desc order')):

    valid_fields = ['age', 'gpa', 'year']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order select between asc and desc')
    
    data = load_data()
    students = data.get('students', [])

    sort_order = True if order=='desc' else False

    sorted_students = sorted(students, key=lambda x: x.get(sort_by, 0), reverse=sort_order)

    return {'students': sorted_students}

@app.post('/create')
def create_student(student: Student):

    # load existing data
    data = load_data()
    students = data.get('students', [])

    # check if the student already exists
    existing_student = next((s for s in students if s['id'] == student.id), None)
    if existing_student:
        raise HTTPException(status_code=400, detail='Student already exists')

    # new student add to the database
    new_student = student.model_dump()
    students.append(new_student)
    
    data['students'] = students

    # save into the json file
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'Student created successfully'})

@app.put('/update/{student_id}')
def update_student(student_id: int, student_update: StudentUpdate):
    """
    Update an existing student's information.
    Only provided fields will be updated, others remain unchanged.
    """
    # load existing data
    data = load_data()
    students = data.get('students', [])
    
    # find student to update
    student_index = next((i for i, s in enumerate(students) if s['id'] == student_id), None)
    
    if student_index is None:
        raise HTTPException(status_code=404, detail='Student not found')
    
    # update only provided fields (exclude_unset=True ignores None values)
    update_data = student_update.model_dump(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(status_code=400, detail='No fields provided to update')
    
    # apply updates to the student
    for key, value in update_data.items():
        students[student_index][key] = value
    
    # recalculate computed fields if GPA or year was updated
    if 'gpa' in update_data or 'year' in update_data:
        student_obj = Student(**students[student_index])
        students[student_index] = student_obj.model_dump()
    
    data['students'] = students
    save_data(data)
    
    return JSONResponse(
        status_code=200, 
        content={
            'message': f'Student with ID {student_id} updated successfully',
            'updated_student': students[student_index]
        }
    )

@app.delete('/delete/{student_id}')
def delete_student(student_id: int):
    """
    Delete a student from the database.
    Returns the deleted student's information.
    """
    # load existing data
    data = load_data()
    students = data.get('students', [])
    
    # find student to delete
    student_index = next((i for i, s in enumerate(students) if s['id'] == student_id), None)
    
    if student_index is None:
        raise HTTPException(status_code=404, detail='Student not found')
    
    # remove student and get their info
    deleted_student = students.pop(student_index)
    
    data['students'] = students
    save_data(data)
    
    return JSONResponse(
        status_code=200, 
        content={
            'message': f'Student {deleted_student["name"]} (ID: {student_id}) deleted successfully',
            'deleted_student': deleted_student,
            'remaining_students': len(students)
        }
    )
"""
POST Request and Request Body in FastAPI
=======================================

What is a Request Body?
======================

A request body is the portion of an HTTP request that contains data sent by the client to the server. 
It is typically used in HTTP methods such as POST, PUT, to transmit structured data (e.g., JSON, XML, form data) for 
the purpose of creating or updating resources on the server. The server parses the request body to extract the 
necessary information and perform the intended operation.

Key Points about Request Body:
=============================

1. **Purpose**: Used to send data from client to server
2. **HTTP Methods**: Commonly used with POST, PUT, PATCH (not with GET)
3. **Data Formats**: Can contain JSON, XML, form data, or other structured data
4. **Server Processing**: Server parses the request body to extract information
5. **Operations**: Typically used for creating or updating resources

In FastAPI:
==========
- Request bodies are automatically parsed and validated using Pydantic models
- FastAPI converts JSON data into Python objects
- Automatic validation ensures data integrity
- Type hints provide clear API documentation
"""
