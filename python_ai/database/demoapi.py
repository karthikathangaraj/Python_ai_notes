from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pydantic import BaseModel

# ===========================
# MySQL Connection
# ===========================

DATABASE_URL = "mysql+pymysql://root:root@localhost:3305/python_ai1"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# ===========================
# Table Model (ORM)
# ===========================

class Employee(Base):
    __tablename__ = "employee"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    age = Column(Integer)
    department = Column(String(100))


# Create Table
Base.metadata.create_all(bind=engine)

# ===========================
# Pydantic Model
# ===========================

class EmployeeSchema(BaseModel):
    name: str
    age: int
    department: str

# ===========================
# FastAPI
# ===========================

app = FastAPI()

# ===========================
# Database Dependency
# ===========================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ===========================
# GET ALL
# ===========================

@app.get("/employees")
def get_all(db: Session = Depends(get_db)):
    return db.query(Employee).all()

# ===========================
# GET BY ID
# ===========================

@app.get("/employees/{id}")
def get_one(id: int, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id == id).first()

    if emp is None:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    return emp

# ===========================
# INSERT
# ===========================

@app.post("/employees")
def add_employee(emp: EmployeeSchema, db: Session = Depends(get_db)):
    new_emp = Employee(
        name=emp.name,
        age=emp.age,
        department=emp.department
    )

    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)

    return {
        "message": "Employee Added",
        "data": new_emp
    }

# ===========================
# UPDATE
# ===========================

@app.put("/employees/{id}")
def update_employee(id: int, emp: EmployeeSchema, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    employee.name = emp.name
    employee.age = emp.age
    employee.department = emp.department

    db.commit()
    db.refresh(employee)

    return {
        "message": "Employee Updated",
        "data": employee
    }

# ===========================
# DELETE
# ===========================

@app.delete("/employees/{id}")
def delete_employee(id: int, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == id).first()

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee Not Found")

    db.delete(employee)
    db.commit()

    return {
        "message": "Employee Deleted"
    }