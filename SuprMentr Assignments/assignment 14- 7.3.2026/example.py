from sklearn.neighbors import NearestNeighbors
import numpy as np

# Example data: [Action, Comedy, Romance]
users = np.array([
    [5, 1, 0],  # User 1
    [4, 1, 1],  # User 2
    [1, 5, 4],  # User 3
    [0, 4, 5]   # User 4
])

# New user preferences
new_user = np.array([[5, 0, 0]])

# KNN model
model = NearestNeighbors(n_neighbors=2)
model.fit(users)

# Find similar users
distance, index = model.kneighbors(new_user)

print("Nearest Users Index:", index)
print("Distance:", distance)