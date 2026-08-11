from fastapi import FastAPI
import joblib 
app = FastAPI()

model = joblib.load("student_model.pkl")
@app.get("/")
def home():
    return {
        "message":"Student Prediction API"
    } 

# @app.post("/predict")
# def predict(data: dict):

#     hours = data["hours"]

#     prediction = model.predict([[hours]])

#     if prediction[0] == 1:
#         result = "PASS"
#     else:
#         result = "FAIL"

#     return {
#         "Prediction":result
#     }
@app.post("/predict")
def predict(data: dict):

    hours = data["hours"]

    prediction = model.predict([[hours]])

    result = "PASS" if prediction[0] == 1 else "FAIL"

    return {"prediction": result}