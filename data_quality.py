
import pandas as pd

# Load dataset
df = pd.read_excel("dataset/Online Retail.xlsx")

print("Dataset loaded successfully!")

# Check missing values
print("\nMISSING VALUES IN EACH COLUMN")

print(df.isnull().sum())


# Calculate missing value percentage

missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMISSING VALUE PERCENTAGE")

print(missing_percentage)


import matplotlib.pyplot as plt
import seaborn as sns

# Missing values visualization

plt.figure(figsize=(10, 5))

sns.heatmap(df.isnull(), cbar=False, cmap="viridis")

plt.title("Missing Values in E-Commerce Dataset")

plt.savefig("visualizations/missing_values.png")

plt.show()


# Check duplicate records

print("\nDUPLICATE RECORD ANALYSIS")

duplicate_count = df.duplicated().sum()

print("Total duplicate records:", duplicate_count)


# Display duplicate records

print("\nDUPLICATE ROWS")

duplicates = df[df.duplicated()]

print(duplicates.head(10))


# Calculate duplicate percentage

duplicate_percentage = (duplicate_count / len(df)) * 100

print("\nDUPLICATE PERCENTAGE")

print(duplicate_percentage, "%")



# Negative Quantity Analysis

print("\nNEGATIVE QUANTITY ANALYSIS")

negative_quantity = df[df["Quantity"] < 0]

print("Total negative quantity records:",
      len(negative_quantity))


# Display negative quantity records

print("\nNEGATIVE QUANTITY RECORDS")

print(negative_quantity.head(10))



# Calculate negative quantity percentage

negative_percentage = (
    len(negative_quantity) / len(df)
) * 100

print("\nNEGATIVE QUANTITY PERCENTAGE")

print(negative_percentage, "%")


# Positive and negative quantity comparison

positive_count = (df["Quantity"] > 0).sum()

negative_count = (df["Quantity"] < 0).sum()

quantity_data = {
    "Type": ["Positive Quantity", "Negative Quantity"],
    "Count": [positive_count, negative_count]
}

quantity_df = pd.DataFrame(quantity_data)

plt.figure(figsize=(8, 5))

sns.barplot(data=quantity_df, x="Type", y="Count")

plt.title("Positive vs Negative Quantity Records")

plt.xlabel("Quantity Type")

plt.ylabel("Number of Records")

plt.savefig("visualizations/quantity_analysis.png")

plt.show()



# Cancelled Transaction Analysis

print("\nCANCELLED TRANSACTION ANALYSIS")

# Identify cancelled transactions
cancelled_transactions = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]

# Count cancelled records
print("Total cancelled records:",
      len(cancelled_transactions))

# Display first 10 cancelled records
print("\nCANCELLED TRANSACTION RECORDS")

print(cancelled_transactions.head(10))


# Calculate cancelled transaction percentage

cancelled_percentage = (
    len(cancelled_transactions) / len(df)
) * 100

print("\nCANCELLED TRANSACTION PERCENTAGE")

print(cancelled_percentage, "%")



# Cancelled Transaction Analysis

print("\nCANCELLED TRANSACTION ANALYSIS")

cancelled_transactions = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]

# Total cancelled records
print("Total cancelled records:",
      len(cancelled_transactions))

# Display first 10 cancelled records
print("\nCANCELLED TRANSACTION RECORDS")

print(cancelled_transactions.head(10))

# Calculate cancelled percentage
cancelled_percentage = (
    len(cancelled_transactions) / len(df)
) * 100

print("\nCANCELLED TRANSACTION PERCENTAGE")


      # Zero and Negative UnitPrice Analysis

print("\nZERO AND NEGATIVE UNIT PRICE ANALYSIS")

# Records with zero unit price
zero_price = df[df["UnitPrice"] == 0]

print("Records with zero unit price:", len(zero_price))

# Records with negative unit price
negative_price = df[df["UnitPrice"] < 0]

print("Records with negative unit price:", len(negative_price))

# Display zero price records
print("\nZERO PRICE RECORDS")
print(zero_price.head(10))

# Display negative price records
print("\nNEGATIVE PRICE RECORDS")
print(negative_price.head(10))

# Data Quality Summary

print("\n========== DATA QUALITY SUMMARY ==========")

print("Total records:", len(df))

print("Missing CustomerID:", df["CustomerID"].isnull().sum())

print("Missing Description:", df["Description"].isnull().sum())

print("Duplicate records:", df.duplicated().sum())

print("Negative Quantity records:", len(negative_quantity))

print("Cancelled transaction records:", len(cancelled_transactions))

print("Zero UnitPrice records:", len(zero_price))

print("Negative UnitPrice records:", len(negative_price))

print("==========================================")