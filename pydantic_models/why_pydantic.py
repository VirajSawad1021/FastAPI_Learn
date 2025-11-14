from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Student(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the student', description='Give the name of the student in less than 50 chars', examples=['Monkey D. Luffy', 'Roronoa Zoro'])]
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

student_info = {'name':'Monkey D. Luffy', 'email':'luffy@strawhat.com', 'course_url':'http://university.com/cs', 'age': 20, 'gpa': 3.8,'contact_details':{'phone':'1234567890'}}

student1 = Student(**student_info)

update_student_data(student1)
