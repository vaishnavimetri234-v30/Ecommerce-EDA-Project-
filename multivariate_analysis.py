import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_data/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

print(df.head())

# 1. Country, Quantity and Total Sales Analysis

country_data = df.groupby("Country").agg({
    "Quantity": "sum",
    "TotalSales": "sum"
}).reset_index()

# Select top 10 countries by total sales
top_countries = country_data.sort_values(
    by="TotalSales",
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

sns.scatterplot(
    data=top_countries,
    x="Quantity",
    y="TotalSales",
    hue="Country",
    s=150
)

plt.title("Country-wise Quantity and Total Sales")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("visualizations/country_quantity_sales.png")

plt.show()

# 2. Monthly Sales Analysis by Year

monthly_data = df.groupby(
    ["Year", "Month"]
)["TotalSales"].sum().reset_index()

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_data,
    x="Month",
    y="TotalSales",
    hue="Year",
    marker="o"
)

plt.title("Monthly Sales Comparison by Year")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()

plt.savefig("visualizations/monthly_sales_by_year.png")

plt.show()

# 3. Country-wise Monthly Sales Analysis

country_month_sales = df.groupby(
    ["Country", "Month"]
)["TotalSales"].sum().reset_index()

# Select top 5 countries by total sales
top_5_countries = (
    df.groupby("Country")["TotalSales"]
    .sum()
    .nlargest(5)
    .index
)

filtered_data = country_month_sales[
    country_month_sales["Country"].isin(top_5_countries)
]

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=filtered_data,
    x="Month",
    y="TotalSales",
    hue="Country",
    marker="o"
)

plt.title("Monthly Sales Trends Across Top 5 Countries")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(range(1, 13))
plt.grid(True)

plt.tight_layout()

plt.savefig("visualizations/country_monthly_sales.png")

plt.show()

# 4. Quantity, Unit Price and Total Sales Analysis

sample_df = df.sample(n=3000, random_state=42)

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=sample_df,
    x="Quantity",
    y="TotalSales",
    hue="UnitPrice",
    palette="viridis",
    alpha=0.7
)

plt.title("Quantity vs Total Sales by Unit Price")
plt.xlabel("Quantity")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("visualizations/quantity_sales_price.png")

plt.show()

# 5. Customer Purchase Behaviour by Country

customer_data = df.dropna(subset=["CustomerID"])

customer_sales = customer_data.groupby(
    ["Country", "CustomerID"]
)["TotalSales"].sum().reset_index()

# Calculate average spending per customer in each country
average_customer_sales = customer_sales.groupby(
    "Country"
)["TotalSales"].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=average_customer_sales.index,
    y=average_customer_sales.values
)

plt.title("Top 10 Countries by Average Customer Spending")
plt.xlabel("Country")
plt.ylabel("Average Customer Spending")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/customer_spending_by_country.png")

plt.show()

# 6. Day-wise and Hour-wise Sales Analysis

df["Weekday"] = df["InvoiceDate"].dt.day_name()

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

sales_pivot = df.pivot_table(
    values="TotalSales",
    index="Weekday",
    columns="Hour",
    aggfunc="sum",
    fill_value=0
)

sales_pivot = sales_pivot.reindex(day_order, fill_value=0)

plt.figure(figsize=(14, 6))

sns.heatmap(
    sales_pivot,
    cmap="YlOrRd",
    annot=False
)

plt.title("Sales Analysis by Weekday and Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Weekday")

plt.tight_layout()

plt.savefig("visualizations/weekday_hour_sales_heatmap.png")

plt.show()

# 7. Product Performance by Country

product_country = df.groupby(
    ["Country", "Description"]
)["Quantity"].sum().reset_index()

# Select top 5 countries by quantity sold
top_countries = (
    df.groupby("Country")["Quantity"]
    .sum()
    .nlargest(5)
    .index
)

filtered_data = product_country[
    product_country["Country"].isin(top_countries)
]

# Find top 5 products overall
top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .nlargest(5)
    .index
)

filtered_data = filtered_data[
    filtered_data["Description"].isin(top_products)
]

# Create pivot table
product_pivot = filtered_data.pivot_table(
    values="Quantity",
    index="Description",
    columns="Country",
    aggfunc="sum",
    fill_value=0
)

plt.figure(figsize=(12, 6))

sns.heatmap(
    product_pivot,
    annot=True,
    fmt=".0f",
    cmap="YlGnBu"
)

plt.title("Top Products Performance Across Top Countries")
plt.xlabel("Country")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig("visualizations/product_country_heatmap.png")

plt.show()

# 8. Multivariate Correlation Analysis

correlation_data = df[
    ["Quantity", "UnitPrice", "TotalSales", "Hour", "Month"]
]

correlation_matrix = correlation_data.corr()

print("\nMULTIVARIATE CORRELATION MATRIX")
print(correlation_matrix)

# Create heatmap
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Multivariate Correlation Heatmap")

plt.tight_layout()

plt.savefig("visualizations/multivariate_correlation.png")

plt.show()

# 9. Multivariate Pairplot Analysis

sample_df = df[
    ["Quantity", "UnitPrice", "TotalSales", "Hour"]
].sample(n=2000, random_state=42)

sns.pairplot(
    sample_df,
    diag_kind="hist"
)

plt.savefig("visualizations/multivariate_pairplot.png")

plt.show()

# 10. Multivariate Analysis Summary

print("\n========== MULTIVARIATE ANALYSIS SUMMARY ==========")

print("1. Country, Quantity and Total Sales")
print("2. Monthly Sales Analysis by Year")
print("3. Country-wise Monthly Sales")
print("4. Quantity, Unit Price and Total Sales")
print("5. Customer Purchase Behaviour by Country")
print("6. Day-wise and Hour-wise Sales")
print("7. Product Performance by Country")
print("8. Multivariate Correlation Analysis")
print("9. Multivariate Pairplot Analysis")

print("\nMultivariate Analysis Completed Successfully!")