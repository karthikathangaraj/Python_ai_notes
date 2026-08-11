from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_users(city: str = None, active: bool = None):
    return {"city": city, "active": active}
