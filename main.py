from fastapi.openapi.utils import status_code_ranges
import json
from fastapi import FastAPI, HTTPException,Path

app = FastAPI()

@app.get("/")
def greet():
    return {
        "message": "Hello, Welcome to Coding School"
    }

@app.get("/hello")
def hello():
    return {
        "message":"hello my name is Himanshu"
    }


def get_data():
    with open("student.json", "r") as file:
        return json.load(file)

@app.get('/student')
def student():
    return get_data()

@app.get("/student/{student_id}")
def get_id(student_id: str= Path(...,description="the id of the student",example=["S001"])):
    data = get_data()
    if student_id in data:
        return data[student_id]
    raise HTTPException(status_code=404, detail="Student not found")


@app.get('/filter')
def filter_student(course: str):
    data = get_data()
    filtered = {}
    for student_id, info in data.items():
        if info["course"].lower() == course.lower():
            filtered[student_id] = info
    return filtered

sort_field = ["marks", "age", "name"]
sort_order = ["ASC", "DESC"]

@app.get('/sort')
def sort_student(sort_by: str, order: str = "ASC"):
    if sort_by not in sort_field:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid sort '{sort_by}', choose from {sort_field}"
        )
    if order.upper() not in sort_order:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid order '{order}', choose from {sort_order}"
        )

    data = get_data()
    reverse_order = order.upper() == "DESC"
    sorted_data = dict(
        sorted(data.items(), key=lambda item: item[1][sort_by], reverse=reverse_order)
    )
    return sorted_data