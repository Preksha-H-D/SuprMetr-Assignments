import pandas as pd


df = pd.read_csv(r"C:\Users\PREKSHA\Documents\SuprMentr Assignments\assignmnet 7\data.csv")


print("Top 5 Rows:\n")
print(df.head())


max_values = df.max(numeric_only=True)
highest_column = max_values.idxmax()

print("\nColumn with highest value:", highest_column)
print("Highest value:", max_values.max())

print("\nMissing Values:\n")
print(df.isnull().sum())