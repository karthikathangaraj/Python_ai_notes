import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor 

# Dataset
data = {
    "DataUsage":[5,10,15,20,25,30],
    "MonthlyBill":[250,400,600,850,1100,1450]
}
df = pd.DataFrame(data)

# Features
X=df[["DataUsage"]]

# Target
y=df["MonthlyBill"]
model=RandomForestRegressor(
    n_estimators=100,
    random_state=42
)
model.fit(X,y) 
new_customer=[[18]]

prediction=model.predict(new_customer)

print("Predicted Bill:",prediction[0])
X_grid=np.arange(5,30,0.1).reshape(-1,1)

plt.figure(figsize=(8,5))

plt.scatter(X,y,color="blue",s=80)

plt.plot(
    X_grid,
    model.predict(X_grid),
    color="red",
    linewidth=2
)

plt.xlabel("Data Usage (GB)")
plt.ylabel("Monthly Bill (₹)")
plt.title("Random Forest Regression")

plt.grid(True)

plt.show()