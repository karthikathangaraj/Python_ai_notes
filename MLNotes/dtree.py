import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeRegressor
from sklearn.tree import plot_tree

# Dataset
data = {
    "DataUsage":[5,10,15,20,25,30],
    "MonthlyBill":[250,400,600,850,1100,1450]
}

df = pd.DataFrame(data)

# Features
X = df[["DataUsage"]]

# Target
y = df["MonthlyBill"]

# Model
model = DecisionTreeRegressor(random_state=42)

# Train
model.fit(X,y)

# Predict
new_customer=[[18]]

prediction=model.predict(new_customer)

print("Predicted Bill:",prediction[0])

# Decision Tree
plt.figure(figsize=(15,8))

plot_tree(
    model,
    feature_names=["DataUsage"],
    filled=True,
    rounded=True
)

plt.show()

# Graph
X_grid=np.arange(5,31,0.1).reshape(-1,1)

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
plt.title("Decision Tree Regression")

plt.grid(True)

plt.show()