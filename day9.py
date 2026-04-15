# Day 9: Dictionaries
# A dictionary stores data in key value-pairs
person = {
    "name": "Eric",
    "age": 21,
    "city": "Dar es Salaam"
}

# Accessing dictionary values
print("Name: " + person["name"])
print("Age: " + str(person["age"]))
print("City: " + person["city"] + "\n")

# Add new key-value pairs
person["hobby"]= "Coding"
print("Added hobby: " + person["hobby"] + "\n")

# Updating values 
person["age"] = 22
print("Updated age: " + str(person["age"]) + "\n")

# Looping through dictionary
print("Person datails")
for key in person:
    print(key + " -> " + str (person[key]))

# Dictionary with lists
students = {
    "name": "Anna",
    "grades": [85,90,78]
}

print("\nstudents: " + students["name"])
print("Grades: ")
for grades in students["grades"]:
    print("- " + str(grades))
