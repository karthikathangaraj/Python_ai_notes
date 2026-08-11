import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# -----------------------------
# Dataset (One Big Cake)
# -----------------------------
data = {
    "Height": [120, 121, 122, 160, 161, 162, 190, 191, 192],
    "Weight": [40, 42, 43, 60, 62, 63, 80, 82, 83]
}

df = pd.DataFrame(data)

print("Original Dataset (One Big Cake)")
print(df)

# ------------------------------------
# STEP 1 : First Cut (Cake -> 2 Pieces)
# ------------------------------------
kmeans1 = KMeans(n_clusters=3, random_state=42)

df["Cluster"] = kmeans1.fit_predict(df[["Height", "Weight"]])

print("\nAfter First Split")
print(df)

# Plot First Split
plt.figure(figsize=(6,5))
plt.scatter(df["Height"], df["Weight"],
            c=df["Cluster"], s=120)

plt.scatter(kmeans1.cluster_centers_[:,0],
            kmeans1.cluster_centers_[:,1],
            marker='X',
            s=250)

plt.title("Step 1 : Cake Split into 2 Pieces")
plt.xlabel("Height")
plt.ylabel("Weight")
plt.show()

# ------------------------------------
# STEP 2 : Cut One Piece Again
# ------------------------------------
cluster1 = df[df["Cluster"] == 1].copy()

kmeans2 = KMeans(n_clusters=2, random_state=42)

cluster1["SubCluster"] = kmeans2.fit_predict(
    cluster1[["Height", "Weight"]]
)

print("\nAfter Second Split")
print(cluster1)

# Plot Second Split
plt.figure(figsize=(6,5))
plt.scatter(cluster1["Height"],
            cluster1["Weight"],
            c=cluster1["SubCluster"],
            s=120)

plt.scatter(kmeans2.cluster_centers_[:,0],
            kmeans2.cluster_centers_[:,1],
            marker='X',
            s=250)

plt.title("Step 2 : One Piece Split Again")
plt.xlabel("Height")
plt.ylabel("Weight")
plt.show()