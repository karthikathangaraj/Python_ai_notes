import pandas as pd

from sklearn.linear_model import ElasticNet

# Dataset
data = {
    "DataUsage":[5,10,15,20,25,30],
    "CallHours":[20,40,60,80,100,120],
    "SMS":[100,200,250,300,350,400],
    "MonthlyBill":[250,450,650,850,1050,1250]
}

df = pd.DataFrame(data)

# Features
X = df[["DataUsage","CallHours","SMS"]]

# Target
y = df["MonthlyBill"]

# Model
model = ElasticNet(
    alpha=1.0,
    l1_ratio=0.5,
    random_state=42
)

# Train
model.fit(X,y)

# Prediction
new_customer=[[18,70,280]]

prediction=model.predict(new_customer)

print("Predicted Bill:",prediction[0])

print("\nCoefficients")

for feature,coef in zip(X.columns,model.coef_):
    print(feature,":",coef)