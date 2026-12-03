
import pandas as pd
import numpy as np

df = pd.read_csv("raw_customer_data.csv")

original_rows = len(df)
missing_before = int(df.isnull().sum().sum())
duplicates_before = int(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates().copy()

# Standardize text
for col in ["Gender", "City"]:
    df[col] = df[col].astype("string").str.strip().str.title()

# Validate and clean values
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df.loc[~df["Age"].between(18, 100), "Age"] = np.nan

df["PurchaseAmount"] = pd.to_numeric(df["PurchaseAmount"], errors="coerce")
df.loc[df["PurchaseAmount"] < 0, "PurchaseAmount"] = np.nan

df["PurchaseDate"] = pd.to_datetime(df["PurchaseDate"], errors="coerce")

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Gender"] = df["Gender"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["PurchaseAmount"] = df["PurchaseAmount"].fillna(df["PurchaseAmount"].median())

# Save cleaned data
df.to_csv("cleaned_customer_data.csv", index=False)

# Generate summary
summary = pd.DataFrame({
    "Metric": [
        "Original Rows",
        "Cleaned Rows",
        "Duplicates Removed",
        "Missing Values Before",
        "Missing Values After"
    ],
    "Value": [
        original_rows,
        len(df),
        duplicates_before,
        missing_before,
        int(df.isnull().sum().sum())
    ]
})

summary.to_csv("cleaning_summary.csv", index=False)

print(summary)
print("Cleaning completed successfully!")
