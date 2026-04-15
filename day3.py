# Ask for the user's age
age = int(input("How old are you?"))

# Make decision
if age < 13:
    print("You are a child")
elif age < 18:
    print("You are a teenager")
elif age < 60:
    print("you are an adult")
else:
    print("You are a senior citizen")
    