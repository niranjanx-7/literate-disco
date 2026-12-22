import pandas as pd

df = pd.read_csv("Libs/admissions.csv")

# Check column names
print("Column Names:")
print(df.columns.tolist())

# Check dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Check data types and non-null values
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())