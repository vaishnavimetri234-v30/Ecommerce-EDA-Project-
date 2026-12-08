import pandas as pd

# Load original dataset
df = pd.read_excel("dataset/Online Retail.xlsx")

print("Original dataset loaded successfully!")

# Display original dataset shape
print("Original dataset shape:", df.shape)

# Create a copy of original dataset
cleaned_df = df.copy()

print("Copy created successfully!")

# Display copied dataset shape
print("Copied dataset shape:", cleaned_df.shape)

# Check missing values

print("\nMISSING VALUES BEFORE CLEANING")

print(cleaned_df.isnull().sum())

# Investigate missing Description values

missing_description = cleaned_df[
    cleaned_df["Description"].isnull()
]

print("\nRECORDS WITH MISSING DESCRIPTION")

print("Total missing descriptions:", len(missing_description))

print(missing_description.head(10))

# Fill missing Description values

cleaned_df["Description"] = cleaned_df["Description"].fillna(
    "Unknown Product"
)

print("\nMISSING DESCRIPTION AFTER CLEANING")

print(cleaned_df["Description"].isnull().sum())

print("\nUPDATED DESCRIPTION VALUES")

print(cleaned_df["Description"].value_counts().head())

# Handle missing CustomerID values

print("\nMISSING CUSTOMER IDs BEFORE CLEANING")

print(cleaned_df["CustomerID"].isnull().sum())

# Keep missing CustomerID records unchanged

print("\nMISSING CUSTOMER IDs AFTER HANDLING")

print(cleaned_df["CustomerID"].isnull().sum())

# Check total records
print("\nTOTAL RECORDS AFTER HANDLING CUSTOMER IDs")

print(len(cleaned_df))

# Duplicate Record Analysis

print("\nDUPLICATE RECORDS BEFORE CLEANING")

print(cleaned_df.duplicated().sum())

# Remove duplicate records

cleaned_df = cleaned_df.drop_duplicates()

print("\nDUPLICATE RECORDS AFTER CLEANING")

print(cleaned_df.duplicated().sum())

# Display updated dataset shape

print("\nDATASET SHAPE AFTER REMOVING DUPLICATES")

print(cleaned_df.shape)

# Separate Cancelled Transactions

# Identify cancelled transactions
cancelled_df = cleaned_df[
    cleaned_df["InvoiceNo"].astype(str).str.startswith("C")
]

# Store normal sales transactions
sales_df = cleaned_df[
    ~cleaned_df["InvoiceNo"].astype(str).str.startswith("C")
]

print("\nCANCELLED TRANSACTION ANALYSIS")

print("Cancelled records:", len(cancelled_df))

print("Normal sales records:", len(sales_df))

print("Total records:", len(cleaned_df))

# Separate Negative Quantity Records

# Identify negative quantity records
negative_quantity_df = sales_df[
    sales_df["Quantity"] < 0
]

# Keep positive quantity sales records
positive_sales_df = sales_df[
    sales_df["Quantity"] > 0
]

print("\nNEGATIVE QUANTITY ANALYSIS")

print("Negative quantity records:", len(negative_quantity_df))

print("Positive sales records:", len(positive_sales_df))

print("Total normal invoice records:", len(sales_df))

# UnitPrice Analysis

# Identify zero price records
zero_price_df = positive_sales_df[
    positive_sales_df["UnitPrice"] == 0
]

# Identify negative price records
negative_price_df = positive_sales_df[
    positive_sales_df["UnitPrice"] < 0
]

# Keep records with positive prices
valid_price_df = positive_sales_df[
    positive_sales_df["UnitPrice"] > 0
]

print("\nUNIT PRICE ANALYSIS")

print("Zero price records:", len(zero_price_df))

print("Negative price records:", len(negative_price_df))

print("Valid price records:", len(valid_price_df))

# Feature Engineering

# Create TotalSales column
valid_price_df["TotalSales"] = (
    valid_price_df["Quantity"] *
    valid_price_df["UnitPrice"]
)

print("\nTOTAL SALES COLUMN CREATED")

print(valid_price_df[
    ["InvoiceNo", "Quantity", "UnitPrice", "TotalSales"]
].head(10))
# Extract date-related information

valid_price_df["Year"] = valid_price_df["InvoiceDate"].dt.year

valid_price_df["Month"] = valid_price_df["InvoiceDate"].dt.month

valid_price_df["Day"] = valid_price_df["InvoiceDate"].dt.day

valid_price_df["Hour"] = valid_price_df["InvoiceDate"].dt.hour

print("\nDATE COLUMNS CREATED")

print(valid_price_df[
    ["InvoiceDate", "Year", "Month", "Day", "Hour"]
].head(10))

# Save cleaned dataset

import os

# Create folder if it does not exist
os.makedirs("cleaned_data", exist_ok=True)

# Save cleaned data as CSV
valid_price_df.to_csv(
    "cleaned_data/cleaned_online_retail.csv",
    index=False
)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")

print("Final dataset shape:", valid_price_df.shape)

# Verify cleaned dataset

verified_df = pd.read_csv(
    "cleaned_data/cleaned_online_retail.csv"
)

print("\nCLEANED DATASET VERIFICATION")

print("Dataset shape:", verified_df.shape)

print("\nMissing values:")
print(verified_df.isnull().sum())

print("\nFirst 5 records:")
print(verified_df.head()) 