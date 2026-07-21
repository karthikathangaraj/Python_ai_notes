from fastapi import FastAPI, HTTPException

app = FastAPI()

employees = [
    {"id": 1, "name": "John", "age": 25},
    {"id": 2, "name": "Alice", "age": 30}
]

# GET - Get all employees
@app.get("/")
def get_employees():
    return employees


# POST - Add employee
@app.post("/")
def add_employee(employee: dict):
    employees.append(employee)
    return {
        "message": "Employee Added",
        "data": employee
    }


# PUT - Update employee
@app.put("/")
def update_employee(employee: dict):

    for i in range(len(employees)):
        if employees[i]["id"] == employee["id"]:
            employees[i] = employee
            return {
                "message": "Employee Updated",
                "data": employee
            }

    raise HTTPException(status_code=404, detail="Employee not found")


# PATCH - Update only specific fields
@app.patch("/")
def patch_employee(employee: dict):

    for emp in employees:
        if emp["id"] == employee["id"]:
            emp.update(employee)
            return {
                "message": "Employee Partially Updated",
                "data": emp
            }

    raise HTTPException(status_code=404, detail="Employee not found")


# DELETE - Delete employee
@app.delete("/")
def delete_employee(employee: dict):

    for emp in employees:
        if emp["id"] == employee["id"]:
            employees.remove(emp)
            return {
                "message": "Employee Deleted",
                "data": emp
            }

    raise HTTPException(status_code=404, detail="Employee not found")