# Day 11: Intro to Analytics 

import pandas as pd

# Create a dataset (like an excel table)
data = {
    "Name": ["Eric", "Anna", "James", "Sophia", "John"],
    "Math": [90, 85, 78, 92, 88],
    "English": [85, 95, 80, 89, 78],
    "Science": [88, 79, 84, 91, 87]
}
# Convert into a DataFrame {table}
df = pd.DataFrame(data)

# Show the table 
print("Student Scores")
print(df)

#1. Show the average score in each subject
print("\nHighest Scores:")
print(df.mean(numeric_only=True))

#2. Show the highest score in each subject
print("\nHighest Scores:")
print(df.max(numeric_only=True))

#3. Show who got the highest Math score
best_math = df.loc[df["Math"].idxmax()]
print("\nBest in Math:", best_math["Name"], "with", best_math["Math"])
