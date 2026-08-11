from fastapi import FastAPI

app = FastAPI()  # Create FastAPI instance

@app.get("/")  # HTTP GET endpoint
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/items/{item_id}")  # Path parameter
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}
