import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\PREKSHA\Documents\SuprMentr Assignments\assignment 11\data.csv")

print("Original Data:\n", df)

# 1. Handle missing values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Marks"].fillna(df["Marks"].mean(), inplace=True)

# 2. Remove duplicates
df.drop_duplicates(inplace=True)

# 3. Standardize text (City names)
df["City"] = df["City"].str.upper()

print("\nCleaned Data:\n", df)