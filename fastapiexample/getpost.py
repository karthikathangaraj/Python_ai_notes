from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Define a Pydantic model for validation
class Item(BaseModel):
    name: str
    price: float

# In-memory storage
items: List[Item] = []

# POST endpoint to add an item
@app.post("/items/")
def create_item(item: Item):
    items.append(item)  # Add the item instance to the list
    return {"message": "Item created", "item": item}

# GET endpoint to retrieve all items
@app.get("/items/")
def get_items():
    return {"items": items}  # Returning the list of Pydantic models works automatically
