from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Employee(BaseModel):
    name: str
    salary: float
    department: str
    active: bool
class Address(BaseModel):
    city: str
    state: str
    pincode: int

class Student(BaseModel):
    name: str
    age: int
    address: Address
    course:list[str]
    marks: dict[str,int]

class Book(BaseModel):
    title: str
    author: str

class Library(BaseModel):
    name: str
    books: list[Book]
@app.post("/employee")
def employee(emp: Employee):

    return {
        "Employee": emp
    }

@app.post("/students")
def student(student: Student,b1:Book):

    return student