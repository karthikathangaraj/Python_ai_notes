import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler

# Dataset
data = {
    "DataUsage":[5,10,15,20,25,30],
    "MonthlyBill":[250,420,650,920,1200,1600]
}

df = pd.DataFrame(data)

X = df[["DataUsage"]]
y = df["MonthlyBill"]

# Scaling
sc_X = StandardScaler()
sc_y = StandardScaler()

X_scaled = sc_X.fit_transform(X)
y_scaled = sc_y.fit_transform(
    y.values.reshape(-1,1)
).ravel()

# Model
model = SVR(
    kernel="rbf",
    C=100,
    epsilon=0.1
)

# Train
model.fit(X_scaled,y_scaled)

# Predict
new_customer=[[18]]

prediction=model.predict(
    sc_X.transform(new_customer)
)

prediction=sc_y.inverse_transform(
    prediction.reshape(-1,1)
)

print("Predicted Bill:",prediction[0][0])

print("Predicted Bill:",prediction[0][0])
X_grid=np.arange(5,30,0.1).reshape(-1,1)

plt.figure(figsize=(8,5))

plt.scatter(X,y,color="blue",s=80)

plt.plot(
    X_grid,
    sc_y.inverse_transform(
        model.predict(
            sc_X.transform(X_grid)
        ).reshape(-1,1)
    ),
    color="red",
    linewidth=2
)

plt.xlabel("Data Usage (GB)")
plt.ylabel("Monthly Bill (₹)")
plt.title("Support Vector Regression")

plt.grid(True)

plt.show()