from fastapi import FastAPI

app = FastAPI()

emp=[]
@app.get("/")
def getdata():
    return emp 

@app.post("/")
def add_employee(emp1: dict):
    emp.append(emp1)
    return {
        "message": "Employee Added",
        "data": emp1
    }

@app.put("/{id}")
def update_employee(id: int, emp1: dict):
    for i in range(len(emp)):
        if emp[i]["id"] == id:
            emp[i] = emp1
            return {
                "message": "Employee Updated",
                "data": emp1
            }

    return {
        "message": "Employee Not Found"
    }