# from fastapi import FastAPI, HTTPException

# app = FastAPI()

# students = {
#     1: "John",
#     2: "Alice",
#     3: "David"
# }
# class StudentExistsException(Exception):

#     def __init__(self, name):
#         self.name = name
# @app.get("/register/{name}")
# def register(name: str):

#     if name in students:
#         raise StudentExistsException(name)

#     students.append(name)

#     return {
#         "message":"Student Registered"
#     }
# @app.get("/students/{student_id}")
# def get_student(student_id: int):

#     if student_id not in students:
#         raise HTTPException(
#             status_code=404,
#             detail="Student Not Found"
#         )

#     return {
#         "id": student_id,
#         "name": students[student_id]
#     }






from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

class StudentExistsException(Exception):

    def __init__(self, name):
        self.name = name

@app.exception_handler(StudentExistsException)
async def student_exists_handler(
    request: Request,
    exc: StudentExistsException
):

    return JSONResponse(
        status_code=409,
        content={
            "error":f"{exc.name} already exists"
        }
    )

students = ["John","Alice"]

@app.get("/register/{name}")
def register(name: str):

    if name in students:
        raise StudentExistsException(name)

    students.append(name)

    return {
        "message":"Student Registered"
    }


















