
import pandas as pd

# Load the Excel dataset
df = pd.read_excel("dataset/Online Retail.xlsx")

# Display first 5 records
print("FIRST 5 RECORDS")
print(df.head())

# Display last 5 records
print("\nLAST 5 RECORDS")
print(df.tail())


# Display dataset dimensions
print("\nDATASET DIMENSIONS")
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])

# Display complete shape
print("Dataset shape:", df.shape)


# Display column names
print("\nCOLUMN NAMES")

print(df.columns)


# Display data types
print("\nDATA TYPES")

print(df.dtypes)


# Identify numerical columns
print("\nNUMERICAL COLUMNS")

numerical_columns = df.select_dtypes(include=["number"]).columns

print(numerical_columns)


# Identify categorical columns
print("\nCATEGORICAL COLUMNS")

categorical_columns = df.select_dtypes(include=["object"]).columns

print(categorical_columns)


# Statistical summary
print("\nSTATISTICAL SUMMARY")

print(df.describe())


# Statistical summary of categorical columns
print("\nCATEGORICAL SUMMARY")

print(df.describe(include="object"))


# Count unique values in important columns

print("\nUNIQUE VALUES")

print("Unique Customers:", df["CustomerID"].nunique())

print("Unique Products:", df["StockCode"].nunique())

print("Unique Countries:", df["Country"].nunique())

print("Unique Invoices:", df["InvoiceNo"].nunique())


# Check missing values

print("\nMISSING VALUES")

print(df.isnull().sum())


# Total missing values

print("\nTOTAL MISSING VALUES")

print(df.isnull().sum().sum())


# Missing value percentage

print("\nMISSING VALUE PERCENTAGE")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage)
