from typing import Generic, TypeVar
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

T = TypeVar("T")

class Response(BaseModel, Generic[T]):
    success: bool
    message: str
    data: T

class Student(BaseModel):
    id: int
    name: str
    age: int

@app.get("/student", response_model=Response[Student])
def get_student():

    student = Student(
        id=1,
        name="John",
        age=22
    )

    return Response(
        success=True,
        message="Student Found",
        data=student
    )