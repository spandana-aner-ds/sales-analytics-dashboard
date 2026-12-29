
import pandas as pd

# Load the dataset
file_path = "Data/Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("Original Dataset Shape:", df.shape)

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Remove duplicate rows
df = df.drop_duplicates()

# 3. Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# 4. Remove rows with invalid dates
df = df.dropna(subset=["Order Date", "Ship Date"])

# 5. Clean column names
df.columns = df.columns.str.strip()

# 6. Check data types
print("\nData Types:")
print(df.dtypes)

# 7. Final dataset information
print("\nCleaned Dataset Shape:", df.shape)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

# 8. Save cleaned dataset
df.to_csv("Data/cleaned_sales_data.csv", index=False)

print("\nCleaned dataset saved successfully!")
