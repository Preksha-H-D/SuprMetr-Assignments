import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv(r"C:\Users\PREKSHA\Documents\SuprMentr Assignments\assignment 12\house_data.csv")

# Features and label
X = df[["Area"]]
y = df["Price"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict price for new house
new_house = pd.DataFrame({"Area": [1200]})
predicted_price = model.predict(new_house)

print("Predicted price for 1200 sq.ft:", predicted_price[0])