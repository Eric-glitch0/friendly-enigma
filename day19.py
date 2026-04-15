import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Create charts folder if not exists 
if not os.path.exists("charts"):
    os.makedirs("charts")

# 2. Load dataset 
df = pd.read_csv("sales_data.csv")

print("\nPreview of Data")
print(df.head())

# 3. PLOT 1: Sales Trend per Month
plt.figure()
df.groupby("Month")["Sales"].sum().plot(kind="line")
plt.title("Total Sales per Month")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.savefig("charts/sales_per_month.png")
plt.close()

# 4. PLOT 2: Sales by Region
plt.figure()
df.groupby("Month")["Sales"].sum().plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.savefig("charts/sales_by_region.png")
plt.close()

# 5.PLOT 3: Salesperson Performance
plt.figure()
df.groupby("Salesperson")["Sales"].mean().plot(kind="bar")
plt.title("Sales Performance by Average")
plt.xlabel("Salesperson")
plt.ylabel("Average Sales")
plt.savefig("charts/salesperson_avg_sales.png")

# 6. PLOT 4: Expenses vs Sales Trend
plt.figure()
plt.plot(df["Month"], df["Sales"], label="Sales")
plt.plot(df["Month"], df["Expenses"], label="Expenses")
plt.title("Sales vs Expenses Trend")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.savefig("charts/expenses_vs_sales_trend.png")
plt.close()

print("n\All Charts created successfully!")
print("Check Your Charts Folder")