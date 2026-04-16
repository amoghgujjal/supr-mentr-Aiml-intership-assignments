import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

print("Original Dataset:\n")
print(df.head())

# ---------------------------
# Handling Missing Values
# ---------------------------
# Fill numeric columns with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

# Fill text columns with 'Unknown'
df.fillna("Unknown", inplace=True)

# ---------------------------
# Removing Duplicates
# ---------------------------
df.drop_duplicates(inplace=True)

# ---------------------------
# Standardizing Text Columns
# ---------------------------
# Example: standardize 'Name' column
if 'Name' in df.columns:
    df['Name'] = df['Name'].str.lower().str.strip()

# ---------------------------
# Cleaned Dataset
# ---------------------------
print("\nCleaned Dataset:\n")
print(df.head())

# Missing values after cleaning
print("\nRemaining Missing Values:\n")
print(df.isnull().sum())