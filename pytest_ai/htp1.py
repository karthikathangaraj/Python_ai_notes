from fastapi import FastAPI

app = FastAPI()

# @app.post("/employee")
# def add_employee(employee: dict):
#     return employee
# @app.get("/student")
# def get_data(name:str,age:int):
#     return{
#         "Name":name,
#         "Age":age
#     }








from pydantic import BaseModel 
from typing import Optional
class employee(BaseModel):
    id:int
    name:str
    # age: int | None=None
@app.get("/employee",response_model=employee)
def add_employee(employee: employee):
   return {
        "id": 1,
        "name": "John",
        "age": 25,
        "password": "secret123"
    }