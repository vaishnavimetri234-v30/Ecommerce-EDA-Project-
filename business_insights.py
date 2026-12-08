import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_data/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)


# 1. Country generating the highest revenue

country_sales = df.groupby("Country")["TotalSales"].sum()

top_country = country_sales.idxmax()

print("\n1. COUNTRY WITH HIGHEST REVENUE")
print("Country:", top_country)
print("Total Sales:", country_sales.max())


# 2. Best-selling product

product_quantity = df.groupby("Description")["Quantity"].sum()

top_product = product_quantity.idxmax()

print("\n2. BEST-SELLING PRODUCT")
print("Product:", top_product)
print("Quantity Sold:", product_quantity.max())


# 3. Month generating the highest revenue

monthly_sales = df.groupby(
    ["Year", "Month"]
)["TotalSales"].sum()

best_month = monthly_sales.idxmax()

print("\n3. MONTH WITH HIGHEST REVENUE")
print("Year:", best_month[0])
print("Month:", best_month[1])
print("Total Sales:", monthly_sales.max())


# 4. Country with the highest quantity sold

country_quantity = df.groupby("Country")["Quantity"].sum()

print("\n4. COUNTRY WITH HIGHEST QUANTITY SOLD")
print("Country:", country_quantity.idxmax())
print("Quantity:", country_quantity.max())


print("\nBusiness Insights Analysis Started Successfully!")

# 5. Top 10 Products by Revenue

product_revenue = df.groupby("Description")["TotalSales"].sum()

top_10_revenue_products = product_revenue.sort_values(
    ascending=False
).head(10)

print("\n5. TOP 10 PRODUCTS BY REVENUE")
print(top_10_revenue_products)

# 6. Top 10 Countries by Revenue

country_revenue = df.groupby("Country")["TotalSales"].sum()

top_10_countries = country_revenue.sort_values(
    ascending=False
).head(10)

print("\n6. TOP 10 COUNTRIES BY REVENUE")
print(top_10_countries)

# 7. Top 10 Customers by Spending

customer_data = df.dropna(subset=["CustomerID"])

customer_spending = customer_data.groupby(
    "CustomerID"
)["TotalSales"].sum()

top_10_customers = customer_spending.sort_values(
    ascending=False
).head(10)

print("\n7. TOP 10 CUSTOMERS BY SPENDING")
print(top_10_customers)

# 8. Average Order Value Analysis

# Group transaction lines by InvoiceNo
order_sales = df.groupby("InvoiceNo")["TotalSales"].sum()

# Calculate average order value
average_order_value = order_sales.mean()

print("\n8. AVERAGE ORDER VALUE ANALYSIS")
print("Total Orders:", len(order_sales))
print("Total Revenue:", order_sales.sum())
print("Average Order Value:", round(average_order_value, 2))

# 9. Repeat Customer Analysis

customer_data = df.dropna(subset=["CustomerID"])

# Count unique orders placed by each customer
customer_orders = customer_data.groupby(
    "CustomerID"
)["InvoiceNo"].nunique()

# Count repeat customers
repeat_customers = customer_orders[customer_orders > 1]

one_time_customers = customer_orders[customer_orders == 1]

print("\n9. REPEAT CUSTOMER ANALYSIS")

print("Total Identified Customers:", len(customer_orders))

print("Repeat Customers:", len(repeat_customers))

print("One-Time Customers:", len(one_time_customers))

print(
    "Repeat Customer Percentage:",
    round(len(repeat_customers) / len(customer_orders) * 100, 2),
    "%"
)

# 10. Monthly Revenue Growth Analysis

monthly_revenue = df.groupby(
    ["Year", "Month"]
)["TotalSales"].sum().reset_index()

monthly_revenue = monthly_revenue.sort_values(
    by=["Year", "Month"]
)

# Calculate percentage growth compared with previous month
monthly_revenue["Revenue_Growth_Percentage"] = (
    monthly_revenue["TotalSales"].pct_change() * 100
)

print("\n10. MONTHLY REVENUE GROWTH ANALYSIS")

print(monthly_revenue)

# 11. Country-wise Revenue Contribution

country_revenue = df.groupby("Country")["TotalSales"].sum()

total_revenue = country_revenue.sum()

revenue_contribution = (
    country_revenue / total_revenue
) * 100

top_10_contribution = revenue_contribution.sort_values(
    ascending=False
).head(10)

print("\n11. COUNTRY-WISE REVENUE CONTRIBUTION")

print(top_10_contribution.round(2))

print(
    "\nTotal Revenue Contribution of Top 10 Countries:",
    round(top_10_contribution.sum(), 2),
    "%"
)

# 12. Sales Performance by Product

product_analysis = df.groupby("Description").agg({
    "Quantity": "sum",
    "TotalSales": "sum"
}).reset_index()

# Sort products by revenue
top_products = product_analysis.sort_values(
    by="TotalSales",
    ascending=False
).head(10)

print("\n12. TOP 10 PRODUCTS SALES PERFORMANCE")

print(top_products)

# 13. Business Recommendations

print("\n========== BUSINESS RECOMMENDATIONS ==========")

# Recommendation 1: Best revenue-generating country
country_revenue = df.groupby("Country")["TotalSales"].sum()
best_country = country_revenue.idxmax()

print("\n1. Market Expansion")
print(
    f"{best_country} generates the highest revenue. "
    "The business should maintain its strong presence in this market."
)

# Recommendation 2: Best-selling product
product_quantity = df.groupby("Description")["Quantity"].sum()
best_product = product_quantity.idxmax()

print("\n2. Inventory Management")
print(
    f"{best_product} is the best-selling product by quantity. "
    "The business should monitor its inventory to avoid stock shortages."
)

# Recommendation 3: Repeat customers
customer_data = df.dropna(subset=["CustomerID"])

customer_orders = customer_data.groupby(
    "CustomerID"
)["InvoiceNo"].nunique()

repeat_customers = customer_orders[customer_orders > 1]

repeat_percentage = (
    len(repeat_customers) / len(customer_orders)
) * 100

print("\n3. Customer Retention")
print(
    f"{repeat_percentage:.2f}% of identified customers are repeat customers. "
    "The business can use loyalty programmes and personalised offers "
    "to encourage repeat purchases."
)

# Recommendation 4: Average order value
order_sales = df.groupby("InvoiceNo")["TotalSales"].sum()
aov = order_sales.mean()

print("\n4. Increase Average Order Value")
print(
    f"The average order value is {aov:.2f}. "
    "The business can introduce product bundles and "
    "minimum-order discounts to encourage larger purchases."
)

print("\nBusiness Recommendations Generated Successfully!")