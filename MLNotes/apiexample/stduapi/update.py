import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib 
data = {
    "Hours":[1,2,3,4,5,6,7,8,9,10],
    "Pass":[0,0,0,0,1,1,1,1,1,1]
}

df = pd.DataFrame(data)

X = df[["Hours"]]
y = df["Pass"] 
X = df[["Hours"]]
y = df["Pass"]

model = DecisionTreeClassifier()

model.fit(X,y)

joblib.dump(model,"student_model.pkl")

print("Model Saved Successfully")