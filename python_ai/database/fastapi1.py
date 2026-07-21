from fastapi import FastAPI

app = FastAPI()

@app.get("/users/name/{name}/{user_id}")
def get_user(name:str,user_id: int):
    return {
        "User ID": user_id,
        "name":name
    }

@app.get("/products")
def products(category: str,amt:int,name:str ="A"):
    return {
        "Category": category,
        "price":amt

    }