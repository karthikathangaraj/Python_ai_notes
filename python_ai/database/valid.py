from fastapi import FastAPI
from pydantic import BaseModel, field_validator
from pydantic import BaseModel, Field, field_validator
app = FastAPI()
class Student(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: int = Field(gt=18, lt=60)
    email: str = Field(pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
class Student(BaseModel):

    age: int

    @field_validator("age")
    @classmethod
    def validate_age(cls, value):

        if value < 18:
            raise ValueError("Age must be at least 18")

        if value > 60:
            raise ValueError("Age must be below 60")

        return value

@app.post("/students")
def student(student: Student):
    return student