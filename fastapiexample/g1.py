from fastapi import FastAPI 
from pydantic import BaseModel
a1=FastAPI()

@a1.get("/")
def demo1():
    return "hello"
@a1.get("/l1")
def getdata():
    return "hello welcome "

@a1.get("/l2/{name}")
def getdata(name: str):
    return {"message": f"Hello, welcome {name}"}
class Items(BaseModel):
    name:str
    price:float

@a1.post("/items/")
def create_item(item: Items):
    return {"message": "Item created", "item": item}


