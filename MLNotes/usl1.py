import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans 
data = {
    "Height":[150,152,155,170,172,175],
    "Weight":[45,47,50,70,72,75]
} 
df = pd.DataFrame(data) 

model = KMeans(
    n_clusters=2,
    random_state=42
) 
model.fit(df) 
df["Cluster"] = model.labels_  
print(df) 
plt.figure(figsize=(6,5))

plt.scatter(
    df["Height"],
    df["Weight"],
    c=df["Cluster"],
    s=100
)

# Centroids
plt.scatter(
    model.cluster_centers_[:,0],
    model.cluster_centers_[:,1],
    marker="X",
    s=250
)

plt.xlabel("Height")
plt.ylabel("Weight")
plt.title("K-Means Clustering")
plt.show()