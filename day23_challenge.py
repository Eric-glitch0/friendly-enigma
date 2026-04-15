# Get user info
name = input("What is your name?")
age = int(input("How old are you?"))
fav_number = float(input("What is your favorite number?"))
likes_python = input("Do you like python?(yes/no)").lower()

# Print profile 
print("n\--- Your Proflie")
print("Name:", name)
print("Age:", age)
print("Favorite number", fav_number)
print("Likes Python:", likes_python)

# Make decisions based on age
if age < 13:
    print("You are a child")
elif age < 18:
    print("You are a teenager")
elif age < 30:
    print("You are an adult")
else:
    print("You are a senior citizen")

# Make decisions based on liking python
if likes_python =="yes":
    print("Awesome! 👌")
else:
    print("That,s okay, you should learn it though")