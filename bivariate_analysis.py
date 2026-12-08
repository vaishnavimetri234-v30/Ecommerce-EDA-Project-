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

# 1. Relationship between Quantity and Total Sales

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Quantity"],
    df["TotalSales"],
    alpha=0.3
)

plt.title("Relationship Between Quantity and Total Sales")
plt.xlabel("Quantity")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("visualizations/quantity_vs_total_sales.png")

plt.show()

# 2. Relationship between Unit Price and Total Sales

plt.figure(figsize=(10, 6))

plt.scatter(
    df["UnitPrice"],
    df["TotalSales"],
    alpha=0.3
)

plt.title("Relationship Between Unit Price and Total Sales")
plt.xlabel("Unit Price")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("visualizations/unitprice_vs_totalsales.png")

plt.show()

# 3. Country-wise Total Sales

country_sales = df.groupby("Country")["TotalSales"].sum()

top_countries = country_sales.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_countries.index,
    y=top_countries.values
)

plt.title("Top 10 Countries by Total Sales")
plt.xlabel("Country")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/country_vs_totalsales.png")

plt.show()

# 4. Monthly Sales Trend

monthly_sales = df.groupby("Month")["TotalSales"].sum()

plt.figure(figsize=(10, 6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(range(1, 13))

plt.grid(True)

plt.tight_layout()

plt.savefig("visualizations/monthly_sales_trend.png")

plt.show()

# 5. Country-wise Quantity Sold

country_quantity = df.groupby("Country")["Quantity"].sum()

top_quantity_countries = country_quantity.sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=top_quantity_countries.index,
    y=top_quantity_countries.values
)

plt.title("Top 10 Countries by Quantity Sold")
plt.xlabel("Country")
plt.ylabel("Total Quantity Sold")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/country_vs_quantity.png")

plt.show()

# 6. Hour-wise Total Sales

hourly_sales = df.groupby("Hour")["TotalSales"].sum()

plt.figure(figsize=(10, 6))

plt.bar(
    hourly_sales.index,
    hourly_sales.values
)

plt.title("Hour-wise Total Sales")
plt.xlabel("Hour of the Day")
plt.ylabel("Total Sales")

plt.xticks(range(0, 24))

plt.tight_layout()

plt.savefig("visualizations/hour_vs_totalsales.png")

plt.show()

# 7. Weekday-wise Total Sales

df["Weekday"] = df["InvoiceDate"].dt.day_name()

weekday_sales = df.groupby("Weekday")["TotalSales"].sum()

# Arrange days in correct order
day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

weekday_sales = weekday_sales.reindex(day_order, fill_value=0)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=weekday_sales.index,
    y=weekday_sales.values
)

plt.title("Weekday-wise Total Sales")
plt.xlabel("Day of the Week")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/weekday_vs_totalsales.png")

plt.show()

# 8. Year-wise Total Sales

yearly_sales = df.groupby("Year")["TotalSales"].sum()

plt.figure(figsize=(8, 5))

sns.barplot(
    x=yearly_sales.index,
    y=yearly_sales.values
)

plt.title("Year-wise Total Sales")
plt.xlabel("Year")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("visualizations/year_vs_totalsales.png")

plt.show()

# 9. Correlation Analysis

correlation = df[
    ["Quantity", "UnitPrice", "TotalSales"]
].corr()

print("\nCORRELATION MATRIX")
print(correlation)

# Create heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("visualizations/correlation_heatmap.png")

plt.show()
# 10. Pairplot Analysis

sample_df = df[["Quantity", "UnitPrice", "TotalSales"]].sample(
    n=2000,
    random_state=42
)

sns.pairplot(sample_df)

plt.savefig("visualizations/pairplot_analysis.png")

plt.show()

# 11. Bivariate Analysis Summary

print("\n========== BIVARIATE ANALYSIS SUMMARY ==========")

print("1. Quantity vs Total Sales")
print("2. Unit Price vs Total Sales")
print("3. Country-wise Total Sales")
print("4. Monthly Sales Trend")
print("5. Country-wise Quantity Sold")
print("6. Hour-wise Total Sales")
print("7. Weekday-wise Total Sales")
print("8. Year-wise Total Sales")
print("9. Correlation Analysis")
print("10. Pairplot Analysis")

print("\nBivariate Analysis Completed Successfully!")