import pandas as pd

data = {
    "Hours":[1,2,3,4,5,6],
    "Marks":[15,25,35,45,55,65]
}

df = pd.DataFrame(data)

print(df)  


from sklearn.linear_model import LinearRegression

X = df[["Hours"]]
y = df["Marks"]

model = LinearRegression()

model.fit(X, y) 



import joblib 
joblib.dump(model, "student_marks_model.pkl") 
print("Model Saved Successfully")