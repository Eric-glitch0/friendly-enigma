# Ask the user for their name 
name = input("What is your name")

# Greet the user 
print("Hello, " + name + "! Nice to meet you")

# Ask the user for their age
age = input("How old are you")

# Convert age from string to integer so we can do math
age = int(age)

# Calculate the year they were born
current_year = 2025
birth_year = current_year - age

# Tell the user their birth year
print("So you were born in " + str(birth_year) + ".")

# Say goodbye
print("Have a great day, " + name + "!")
