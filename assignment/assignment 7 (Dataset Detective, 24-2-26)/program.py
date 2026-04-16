import pandas as pd

# Load dataset (example: students.csv)
df = pd.read_csv("students.csv")

# Display top rows
print("Top 5 Rows:")
print(df.head())

# Find highest value in each column
print("\nHighest Values in Each Column:")
print(df.max(numeric_only=True))

# Find column with overall highest value
max_col = df.max(numeric_only=True).idxmax()
max_value = df[max_col].max()

print(f"\nColumn with highest value: {max_col}")
print(f"Highest value: {max_value}")

# Count missing values
print("\nMissing Values Count:")
print(df.isnull().sum())