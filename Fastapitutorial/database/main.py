from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import crud, models, schemas  # note the dot for relative import
from .database import engine, get_db, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/users/", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.get("/users/", response_model=list[schemas.UserResponse])
def read_users(db: Session = Depends(get_db)):
    return crud.get_users(db)
