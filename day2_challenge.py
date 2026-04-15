# Ask for user details 
name = input("What is your name?")
age = int(input("How old are you?"))
fav_num = float(input("What is your favorite number?"))
likes_python = input("Do you like python:?(yes/no):")

# Convert likes_python into a boolean
if likes_python.lower() == "yes":
    likes_python = True
else:
    
    likes_python = False

# Print the original profile
print("\n--- Your profile ---")
print("Name:", name)
print("Age:", age)
print("favorite number:", fav_num)
print("Likes python:", likes_python)

# Update some values
print("\n--- Updated profile ---")
age = age + 1 # Increase age by 1
fav_num = fav_num + 1 # Add 5 to favorite number

# Print the updated profile
print("n\--- Updated Profile ---")
print("Name:", name)
print("Age:", age)
print("Favorite number:", fav_num)
print("Likes python:", likes_python)