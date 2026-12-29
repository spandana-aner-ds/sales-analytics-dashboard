
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Data/cleaned_sales_data.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])

# 1. Key business metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()
average_order_value = total_sales / total_orders

print("===== SALES ANALYSIS =====")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Total Customers: {total_customers:,}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Average Order Value: ${average_order_value:,.2f}")

# 2. Sales by category
print("\n===== SALES BY CATEGORY =====")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

# 3. Profit by region
print("\n===== PROFIT BY REGION =====")
print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False))

# 4. Top 10 products
print("\n===== TOP 10 PRODUCTS =====")
print(df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10))

# 5. Monthly sales
df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales)
