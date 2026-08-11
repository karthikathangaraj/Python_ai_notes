from fastapi import FastAPI
from demo1 
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}
