import pandas as pd

# 1. Create dataset
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Math": [88, 92, 75, 93, 85],
    "Science": [98, 85, 88, 84, 91],
    "English": [78, 81, 86, 89, 83]
}

# 2. Convert into a DataFrame (table)
df = pd.DataFrame(data)

# Show the Table
print("Students Scores")
print(df)

# Analysis Section
# ================

# A. Average score in each subject
print("\nAverage Scores:")

# B. Highest score in each subject 
print("\nHighest Score:")
print(df.max(numeric_only=True))

# C. Lowest score in each subject
print("\nLowest Score:")
print(df.min(numeric_only=True))

# D. Who has the highest Math score
best_math = df.loc[df['Math'].idxmax()]
print("\nHighest in Math", best_math["Name"], "with", best_math["Math"])

# E. Who got the highest average overall
df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)
top_student = df.loc[df["Average"].idxmax()]
print("\nTop Student Overall:", top_student["Name"], "with an average of", round(top_student["Average"], 2))

# F. Sort students by Science score (Highest to Lowest)
print("\nStudents sorted by Science:")
print(df.sort_values(by="Science", ascending=False))

# G. Find students who scored above 90 in any subject
print("\nStudents with score > 90 in any subject:")
print(df[(df["Math"] > 90) | (df["Science"] > 90) | (df["English"] > 90)])
