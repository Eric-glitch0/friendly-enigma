# HANDLING LARGE DATASETS

import pandas as pd

# 1. Load Data

df = pd.read_csv("sales_data.csv") # Make sure the CSV is in the same folder

print("==== FULL DATA PREVIEW ====")
print(df.head()) # Show first 5 rows
print("\nRows:", len(df))
print("Columns:", df.columns.tolist())

# 2. Basic Cleaning

df = df.dropna() # Removes empty cells
df["Sales"] = df["Sales"].astype(float) # Ensures Numerics

# 3. Group By Analysis

# Total sales per month
sales_per_month = df.groupby("Salesperson")["Sales"].sum()

# Average sales per person
avg_sales_per_person = df.groupby("Salesperson")["Sales"].mean()

# Highest sales per region
max_sales_per_region = df.groupby("Region")["Sales"].max()

# 4. Print results

print("\n==== TOTAL SALES PER MONTH ====")
print(sales_per_month)

print("\n==== AVERAGE SALES PER PERSON ====")
print(avg_sales_per_person)

print("\n==== HIGHEST SALES PER REGION ====")
print(max_sales_per_region)

# 5. Filtering The Data

# Showing Only High Perfomers
top_sales = df[df["Sales"] > 5000]

print("\n==== PEOPLE WHO SOLD MORE THAN 5000====")
print(top_sales)

# 6. Export Results

sales_per_month.to_csv("sales_per_month.csv")
avg_sales_per_person.to_csv("avg_sales_per_person.csv")
max_sales_per_region.to_csv("max_sales_per_region.csv")
top_sales.to_csv("top_sales.csv", index=False)

print("\nFiles saved succesfully!")