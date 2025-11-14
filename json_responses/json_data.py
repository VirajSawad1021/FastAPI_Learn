from fastapi import FastAPI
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
