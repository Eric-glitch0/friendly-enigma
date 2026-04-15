import pandas as pd

#student Dataset:
data = {
    "Name": ["Eric", "Bob", "Natalie", "Nathan", "Charlie"],
    "Math": [89, 78, 92, 70, 80],
    "Physics": [97, 53, 87, 76, 79],
    "Chemistry": [85, 78, 68, 99, 67]
}

# Convert into DataFrame
df = pd.DataFrame(data)

print("Student Scores Table:")
print(df)
print("="*40)

# 1. Find the second best student in physics
sorted_physics = df.sort_values(by="Physics", ascending=False)
second_best_physics = sorted_physics.iloc[1]
print("1) Second best in physics:", second_best_physics["Name"], "with", second_best_physics["Physics"])
print("="*40)

# 2. Count how many students are above 85 in Chemistry
chemistry_above_85 = df[df["Chemistry"] > 85]
print("2) Students above 85 in Chemistry:", len(chemistry_above_85))
print(chemistry_above_85[["Name", "Chemistry"]])
print("="*40)

# 3. Find the student who is the second best overall (average score)
df["Average"] = df[["Math", "Physics", "Chemistry"]].mean(axis=1)
sorted_avg = df.sort_values(by="Average", ascending=False)
second_best_overall = sorted_avg.iloc[1]
print("3) Second best Overall:", second_best_overall["Name"], "with an average of", second_best_overall["Average"])
print("="*40)

# 4. Show the students sorted by their average score
print("4) Students sorted by average score:")
print(sorted_avg[["Name", "Average"]])
print("="*40)

# 5. Create a new column 'Grade'
def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    else:
        return "c"

df["Grade"] = df["Average"].apply(assign_grade)
print("5) Student Grade:")
print(df[["Name", "Average", "Grade"]])
