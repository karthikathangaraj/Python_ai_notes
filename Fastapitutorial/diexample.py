from fastapi import FastAPI, Depends
app = FastAPI()

def getexp():
    db={"connection":"this is a db connection"}
    try:
        yield db
    finally:
        print("closing....")
@app.get("/hi")
def getdemo(db=Depends(getexp)):
    return{"msg":"data working with db","db":db}

