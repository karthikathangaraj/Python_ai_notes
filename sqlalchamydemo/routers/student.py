from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Student
from schemas import StudentCreate

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@router.post("/")
def create_student(student: StudentCreate, db: Session = Depends(get_db)):

    new_student = Student(
        name=student.name,
        age=student.age,
        city=student.city
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student

@router.get("/")
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()



@router.get("/{id}")
def get_student(id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@router.put("/{id}")
def update_student(id: int,
                   student: StudentCreate,
                   db: Session = Depends(get_db)):

    existing = db.query(Student).filter(Student.id == id).first()

    if not existing:
        raise HTTPException(status_code=404, detail="Student not found")

    existing.name = student.name
    existing.age = student.age
    existing.city = student.city

    db.commit()
    db.refresh(existing)

    return existing


@router.delete("/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(Student.id == id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted"}