from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated
import re

class Student(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the student', description='Give the name of the student in less than 50 chars', examples=['Vinsmoke Sanji', 'Nami'])]
    email: EmailStr
    course_url: AnyUrl
    age: int = Field(gt=16, lt=100)
    gpa: Annotated[float, Field(gt=0, le=4.0, strict=True)]
    graduated: Annotated[bool, Field(default=None, description='Has the student graduated or not')]
    subjects: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def update_student_data(student: Student):
    print(student.name)
    print(student.age)
    print(student.subjects)
    print(student.graduated)
    print('updated')


# Example usage
student_info = {
    'name':'Vinsmoke Sanji', 
    'email':'sanji@strawhat.com', 
    'course_url':'http://university.com/cs', 
    'age': 20, 
    'gpa': 3.8,
    'contact_details':{'phone':'1234567890'}
}

student1 = Student(**student_info)
update_student_data(student1)


"""
Pydantic - Data Validation and Schema Definition
==============================================

Pydantic is a Python library that uses type hints to validate data and serialize/deserialize it.
It's especially powerful when working with APIs like FastAPI.

What is Pydantic?
================

Pydantic provides a way to define data models that automatically validate input data
and convert it to the correct Python types.

How Pydantic Works:
==================

1. Define a Pydantic model that represents the ideal schema of the data.
   * This includes the expected fields, their types, and any validation constraints
     (e.g., gt=0 for positive numbers).

2. Instantiate the model with raw input data (usually a dictionary or JSON-like structure).
   * Pydantic will automatically validate the data and coerce it into the correct Python types
     (if possible).
   * If the data doesn't meet the model's requirements, Pydantic raises a ValidationError.

3. Pass the validated model object to functions or use it throughout your codebase.
   * This ensures that every part of your program works with clean, type-safe, and 
     logically valid data.

Why Use Pydantic?
================

✅ Automatic Type Validation: Converts and validates data types automatically
✅ Clear Error Messages: Provides detailed validation error information
✅ Type Safety: Ensures your code works with correctly typed data
✅ JSON Serialization: Easy conversion to/from JSON
✅ IDE Support: Better autocomplete and type checking
✅ Documentation: Self-documenting code through type hints

Example Use Cases:
=================
- API request/response validation
- Configuration file parsing
- Data processing pipelines
- Database model validation
- Form data validation
"""