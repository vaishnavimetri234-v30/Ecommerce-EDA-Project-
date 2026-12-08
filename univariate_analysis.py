import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_data/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime format

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("InvoiceDate converted successfully!")

print("Cleaned dataset loaded successfully!")

print("Dataset shape:", df.shape)

print("\nFirst 5 records:")
print(df.head())

# Country-wise Transaction Analysis

country_counts = df["Country"].value_counts()

print("\nCOUNTRY-WISE TRANSACTION COUNT")

print(country_counts.head(10))

# Country-wise Bar Chart

plt.figure(figsize=(12, 6))

country_counts.head(10).plot(
    kind="bar",
    color="skyblue"
)

plt.title("Top 10 Countries by Transaction Records")
plt.xlabel("Country")
plt.ylabel("Number of Transactions")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/country_transactions.png")

plt.show()

# Top 10 Best-Selling Products

product_sales = df.groupby("Description")["Quantity"].sum()

top_products = product_sales.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 BEST-SELLING PRODUCTS")

print(top_products)

# Top 10 Products Bar Chart

plt.figure(figsize=(12, 6))

top_products.plot(
    kind="bar",
    color="orange"
)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product Name")
plt.ylabel("Total Quantity Sold")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()

plt.savefig("visualizations/top_10_products.png")

plt.show()

# Unit Price Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["UnitPrice"],
    bins=50,
    edgecolor="black"
)

plt.title("Distribution of Product Unit Prices")
plt.xlabel("Unit Price")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("visualizations/unit_price_distribution.png")

plt.show()

# Quantity Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Quantity"],
    bins=50,
    edgecolor="black"
)

plt.title("Distribution of Product Quantities")
plt.xlabel("Quantity")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("visualizations/quantity_distribution.png")

plt.show()

# Country-wise Transaction Distribution

country_counts = df["Country"].value_counts()

# Select top 10 countries
top_10_countries = country_counts.head(10)

plt.figure(figsize=(9, 9))

plt.pie(
    top_10_countries,
    labels=top_10_countries.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Transaction Distribution by Top 10 Countries")

plt.tight_layout()

plt.savefig("visualizations/country_distribution_pie.png")

plt.show()

# UnitPrice Box Plot

plt.figure(figsize=(10, 5))

sns.boxplot(x=df["UnitPrice"])

plt.title("Box Plot of Product Unit Prices")
plt.xlabel("Unit Price")

plt.tight_layout()

plt.savefig("visualizations/unit_price_boxplot.png")

plt.show()

# Quantity Box Plot

plt.figure(figsize=(10, 5))

sns.boxplot(x=df["Quantity"])

plt.title("Box Plot of Product Quantities")
plt.xlabel("Quantity")

plt.tight_layout()

plt.savefig("visualizations/quantity_boxplot.png")

plt.show()

# Hour-wise Transaction Analysis

hour_counts = df["Hour"].value_counts().sort_index()

print("\nHOUR-WISE TRANSACTION COUNT")

print(hour_counts)

# Hour-wise Transaction Bar Chart

plt.figure(figsize=(10, 5))

hour_counts.plot(kind="bar", color="purple")

plt.title("Transaction Distribution by Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Transactions")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("visualizations/hourly_transactions.png")

plt.show()

# Month-wise Transaction Analysis

month_counts = df["Month"].value_counts().sort_index()

print("\nMONTH-WISE TRANSACTION COUNT")

print(month_counts)

# Month-wise Transaction Bar Chart

plt.figure(figsize=(10, 5))

month_counts.plot(kind="bar", color="teal")

plt.title("Month-wise Transaction Distribution")
plt.xlabel("Month")
plt.ylabel("Number of Transaction Records")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("visualizations/monthly_transactions.png")

plt.show()

# Day-wise Transaction Analysis

df["Weekday"] = df["InvoiceDate"].dt.day_name()

weekday_counts = df["Weekday"].value_counts()

# Arrange days in correct order
day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

weekday_counts = weekday_counts.reindex(day_order, fill_value=0)

print("\nDAY-WISE TRANSACTION COUNT")

print(weekday_counts)

# Day-wise Transaction Bar Chart

plt.figure(figsize=(10, 5))

weekday_counts.plot(kind="bar", color="coral")

plt.title("Transaction Distribution by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Number of Transaction Records")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/weekday_transactions.png")

plt.show()

# Total Sales Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["TotalSales"],
    bins=50,
    edgecolor="black"
)

plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("visualizations/total_sales_distribution.png")

plt.show()

# Total Sales Box Plot

plt.figure(figsize=(10, 5))

sns.boxplot(x=df["TotalSales"])

plt.title("Box Plot of Total Sales")
plt.xlabel("Total Sales")

plt.tight_layout()

plt.savefig("visualizations/total_sales_boxplot.png")

plt.show()