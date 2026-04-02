import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\PREKSHA\Documents\SuprMentr Assignments\assignment 15- 11.3.2026\mall_data.csv")

# Select features
X = df[["AnnualIncome", "SpendingScore"]]

# Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=0)
df["Cluster"] = kmeans.fit_predict(X)

# Show data
print("\nClustered Data:\n")
print(df)

# Plot clusters
plt.figure()
plt.scatter(df["AnnualIncome"], df["SpendingScore"], c=df["Cluster"])
plt.scatter(kmeans.cluster_centers_[:,0], kmeans.cluster_centers_[:,1], marker='X')
plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation")
plt.show()