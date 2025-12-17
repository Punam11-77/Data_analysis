import pandas as pd
import matplotlib.pyplot as plt

# Read the Excel file
df = pd.read_excel("Coffee Shop Sales.xlsx")

# Calculate total sales
df["total_sales"] = df["transaction_qty"] * df["unit_price"]

# Convert date
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Basic Info
print("="*50)
print("COFFEE SHOP SALES ANALYSIS")
print("="*50)
print(f"\nTotal Sales: ${df['total_sales'].sum():,.2f}")
print(f"Total Transactions: {len(df):,}")
print(f"Average Transaction: ${df['total_sales'].mean():.2f}")
print("\n" + "="*50 + "\n")

# 1. Daily Sales
daily_sales = df.groupby("transaction_date")["total_sales"].sum()

plt.figure(figsize=(12, 5))
plt.plot(daily_sales.index, daily_sales.values, linewidth=2, color='blue')
plt.title("Daily Sales", fontsize=16, fontweight='bold')
plt.xlabel("Date")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("daily_sales.png", dpi=150)
plt.show()

# 2. Top Products
product_sales = df.groupby("product_type")["total_sales"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 6))
plt.barh(product_sales.index, product_sales.values, color='green')
plt.title("Top 10 Products", fontsize=16, fontweight='bold')
plt.xlabel("Sales ($)")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_products.png", dpi=150)
plt.show()

# 3. Sales by Category
category_sales = df.groupby("product_category")["total_sales"].sum()

plt.figure(figsize=(8, 8))
plt.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%', startangle=90)
plt.title("Sales by Category", fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig("category_sales.png", dpi=150)
plt.show()

# 4. Store Performance
store_sales = df.groupby("store_location")["total_sales"].sum()

plt.figure(figsize=(8, 5))
plt.bar(store_sales.index, store_sales.values, color=['red', 'orange', 'purple'])
plt.title("Sales by Store", fontsize=16, fontweight='bold')
plt.ylabel("Sales ($)")
plt.tight_layout()
plt.savefig("store_sales.png", dpi=150)
plt.show()

print("✓ All charts saved!")
print("  - daily_sales.png")
print("  - top_products.png")
print("  - category_sales.png")
print("  - store_sales.png")