import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
data = {
    "Height": [150, 152, 155, 170, 172, 175],
    "Weight": [45, 47, 50, 70, 72, 75]
} 
df = pd.DataFrame(data)

print("Original Data")
print(df)
linked = linkage(df, method='ward')

plt.figure(figsize=(8,5))

dendrogram(linked) 
plt.title("Dendrogram")
plt.xlabel("Students")
plt.ylabel("Euclidean Distance") 
plt.show() 

model = AgglomerativeClustering(
    n_clusters=2,
    metric='euclidean',
    linkage='ward'
) 

clusters = model.fit_predict(df)

df["Cluster"] = clusters

print("\nClustered Data")
print(df)
plt.figure(figsize=(6,5))

plt.scatter(
    df["Height"],
    df["Weight"],
    c=df["Cluster"],
    s=150
)

plt.xlabel("Height")
plt.ylabel("Weight")
plt.title("Agglomerative Clustering")

plt.show()