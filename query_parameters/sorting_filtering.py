from fastapi import FastAPI, HTTPException, Path, status,Query
import json

app=FastAPI()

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


#Query Parameter are optional and are used to filter or sort data(both in ascending and descending order). They are specified in the URL after a question mark (?) and are in the form of key-value pairs.
#Example: /items/?skip=0&limit=10   
#the ? marks the beginning of the query parameters, skip and limit are the keys, and 0 and 10 are their respective values.
# Query parameters are often used for pagination, filtering, and sorting of data in API endpoints.
# In FastAPI, you can define query parameters by simply adding them as function parameters in your path operation functions. FastAPI will automatically recognize them as query parameters if they are not part of the path.
# You can also set default values for query parameters, making them optional. If a client does not provide a value for an optional query parameter, the default value will be used.
# Multiple parameter are seperated by & symbol.
# eg item=pen is a query parameter in /items/?item=pen for filtering items by name.
# eg sort_by=price is a query parameter in /items/?sort_by=price for sorting items by price.  
#eg order=asc is a query parameter in /items/?order=asc for sorting items in ascending order.
#eg page=2 is a query parameter in /items/?page=2 for pagination to get the second page of results.
#eg limit=10 is a query parameter in /items/?limit=10 for limiting the number of results returned to 10.



@app.get("/sort")
def sort_students(sort_by: str = Query(..., description="Field to sort by"), order: str = Query("asc", description="Sort order: 'asc' or 'desc'")):
    """Sort students by a specified field in ascending or descending order."""      
    data = load_data()
    students = data["students"]  # Get the students array
    
    # Define valid fields and orders
    valid_fields = ["name", "age", "grade"]
    valid_orders = ["asc", "desc"]
    
    # Check if the sort field is valid
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Must be one of {valid_fields}")
    
    # Check if the sort order is valid
    if order not in valid_orders:
        raise HTTPException(status_code=400, detail=f"Invalid sort order. Must be one of {valid_orders}")
    
    # Determine if we want reverse order (descending)
    is_descending = (order == "desc")
    
    # Sort the students by the specified field
    sorted_students = sorted(students, key=lambda student: student[sort_by], reverse=is_descending)
    
    return {"students": sorted_students}