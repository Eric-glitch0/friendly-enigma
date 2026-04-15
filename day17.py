import pandas as pd
import matplotlib.pyplot as plt

# CREATE DATASET

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [120, 150, 170, 190, 200],
    "Expenses": [100, 120, 140, 90, 160]
}

df = pd.DataFrame(data)

print("Monthly sales")
print(df)

# BASIC ANALYTICS

summary = df.describe()   # statistical summary
total_sales = df["Sales"].sum()
max_sales = df["Sales"].max()
best_month = df.loc[df["Sales"].idxmax(), "Month"]

# Print Results
print("Data Summary:\n", summary)
print("Total sales:", total_sales)
print("Highest Sales:", max_sales)

# VISUALIZATION

# Line Graph 
df.plot(x="Month", y=["Sales", "Expenses"], marker="o")
plt.title("Sales vs Expenses Trend")
plt.savefig("sales_expenses_trend.png")
plt.close()

# Bar Graph
df.plot(x="Month", y="Sales", kind="bar", color="green")
plt.title("Monthly Sales")
plt.savefig("monthly_sales.png")
plt.close()

# Save to CSV

df.to_csv("business_data.csv", index=False)

# LOG FILE

with open("analytics_log.txt", "a") as log:
    log.write("Sales vs Expenses trend saved as sales_expenses_trend.pnd\n")
    log.write("Monthly Sales bar chart saved as monthly_sales.png\n")
    log.write("Data saved in business_data.csv\n")
    log.write(f"Total sales: {total_sales}\n")
    log.write(f"Best Month: {best_month} with {max_sales} sales\n")

# Print Log Content

with open("analytics_log.txt", "r") as log:
    print("Log File Content:")
    print(log.read())