import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../dataset/cleaned_sales_data.csv")

print("Dataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

# ----------------------------
# 1. Top Products by Sales
# ----------------------------
top_products = df.groupby("Description")["TotalSales"].sum().sort_values(ascending=False).head(5)

top_products.plot(kind="bar")
plt.title("Top 5 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../output/top_products.png")
plt.clf()

# ----------------------------
# 2. Monthly Sales Trend
# ----------------------------
monthly_sales = df.groupby("Month")["TotalSales"].sum()

monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("../output/monthly_sales.png")
plt.clf()

# ----------------------------
# 3. Sales by Country
# ----------------------------
country_sales = df.groupby("Country")["TotalSales"].sum().sort_values(ascending=False).head(5)

country_sales.plot(kind="bar")
plt.title("Top Countries by Sales")
plt.savefig("../output/country_sales.png")
plt.clf()

print("EDA Completed ✅")