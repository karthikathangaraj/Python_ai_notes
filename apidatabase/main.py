from fastapi import FastAPI, HTTPException
from database import get_connection
from model import Student

app = FastAPI()
from fastapi import HTTPException

from database import get_connection
from model import Student
from main import app

@app.post("/students")
def create_student(student: Student):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO students(name, age, city)
        VALUES(%s,%s,%s)
    """

    values = (
        student.name,
        student.age,
        student.city
    )

    cursor.execute(query, values)
    conn.commit()

    student_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return {
        "message": "Student Added",
        "id": student_id
    }

@app.get("/students/{id}")
def get_student(id: int):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM students WHERE id=%s",
        (id,)
    )

    student = cursor.fetchone()

    cursor.close()
    conn.close()

    if student:
        return student

    raise HTTPException(404, "Student Not Found") 

@app.put("/students/{id}")
def update_student(id: int, student: Student):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE students
        SET
            name=%s,
            age=%s,
            city=%s
        WHERE id=%s
    """

    values = (
        student.name,
        student.age,
        student.city,
        id
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Student Updated"}

@app.delete("/students/{id}")
def delete_student(id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Student Deleted"}