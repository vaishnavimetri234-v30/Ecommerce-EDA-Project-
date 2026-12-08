
import pandas as pd

# Load cleaned dataset
df = pd.read_csv(
    "cleaned_data/cleaned_online_retail.csv",
    low_memory=False
)

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Calculate business insights
country_sales = df.groupby("Country")["TotalSales"].sum()
top_country = country_sales.idxmax()

product_quantity = df.groupby("Description")["Quantity"].sum()
top_product = product_quantity.idxmax()

monthly_sales = df.groupby(
    ["Year", "Month"]
)["TotalSales"].sum()

best_month = monthly_sales.idxmax()

order_sales = df.groupby("InvoiceNo")["TotalSales"].sum()
average_order_value = order_sales.mean()

customer_data = df.dropna(subset=["CustomerID"])

customer_orders = customer_data.groupby(
    "CustomerID"
)["InvoiceNo"].nunique()

repeat_customers = customer_orders[customer_orders > 1]

repeat_percentage = (
    len(repeat_customers) / len(customer_orders)
) * 100

# Create report
report = f"""
========================================
 E-COMMERCE BUSINESS INSIGHTS REPORT
========================================

1. DATASET OVERVIEW

Total Transactions: {len(df)}
Total Countries: {df['Country'].nunique()}
Total Products: {df['Description'].nunique()}

2. SALES PERFORMANCE

Highest Revenue Country: {top_country}
Revenue from Top Country: {country_sales.max():.2f}

Best-Selling Product: {top_product}
Quantity Sold: {product_quantity.max()}

3. MONTHLY PERFORMANCE

Best Performing Year and Month: {best_month}
Highest Monthly Revenue: {monthly_sales.max():.2f}

4. CUSTOMER ANALYSIS

Total Identified Customers: {len(customer_orders)}
Repeat Customers: {len(repeat_customers)}
Repeat Customer Percentage: {repeat_percentage:.2f}%

5. ORDER ANALYSIS

Total Orders: {len(order_sales)}
Total Revenue: {order_sales.sum():.2f}
Average Order Value: {average_order_value:.2f}

6. BUSINESS RECOMMENDATIONS

- Strengthen marketing in the highest-revenue country.
- Maintain sufficient stock of best-selling products.
- Introduce loyalty programmes for repeat customers.
- Use product bundles and offers to increase order value.
- Monitor monthly revenue to identify sales trends.

========================================
 END OF REPORT
========================================
"""

# Save report
with open("reports/business_insights_report.txt", "w") as file:
    file.write(report)

print("Business Insights Report Generated Successfully!")
print("Saved inside the reports folder.")
