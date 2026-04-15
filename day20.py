import pandas as pd
import os
from datetime import datetime

# 1. Load data
df = pd.read_csv("sales_data.csv")

# 2. Generate Summary Statistics
total_sales = df["Sales"].sum()
average_sales = df["Sales"].mean()
highest_sales = df["Sales"].max()
lowest_sales = df["Sales"].min()

top_salesperson = df.groupby("Salesperson")["Sales"].sum().idxmax()
top_region = df.groupby("Region")["Sales"].sum().idxmax()

# 3. Create report text
report = f"""
SALES REPORT - {datetime.now().strftime('%Y-%m-%d')}

Total Sales: {total_sales}
Average: {average_sales:.2f}
Highest sales: {highest_sales}
Lowest sales: {lowest_sales}

Top Salesperson: {top_salesperson}
Top Region: {top_region}

Generated automatically by Python.
"""
# 4. Save report
if not os.path.exists("reports"):
    os.makedirs("reports")

file_path = f"reports/sales_report_{datetime.now().strftime('%Y_%m_%d')}.txt"

with open(file_path, "w") as file:
    file.write(report)

print(f"Report saved successfully: {file_path}")
