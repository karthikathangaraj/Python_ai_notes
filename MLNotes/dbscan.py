import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN

# Telecom user locations
data = {
    "X": [10,11,12,50,51,52,100,200],
    "Y": [10,11,10,50,51,50,100,300]
}

df = pd.DataFrame(data)

# DBSCAN Model
model = DBSCAN(eps=5, min_samples=2)

# Predict clusters
df["Cluster"] = model.fit_predict(df)

print(df)

# Plot
plt.figure(figsize=(6,5))

plt.scatter(
    df["X"],
    df["Y"],
    c=df["Cluster"],
    s=150
)

plt.xlabel("Location X")
plt.ylabel("Location Y")
plt.title("Telecom User Clustering using DBSCAN")

plt.show()