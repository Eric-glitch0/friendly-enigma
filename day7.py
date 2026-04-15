# --- Functions in python ---

# This function takes no input and just prints something
def greet():
    print("Hello! Welcome to day 7 of learning python")

# This function takes a name and prints a greeting
def greet_user(name):
    print("Hello, " + name + "!")

# This function adds two numbers and returns the result
def add_numbers(a, b):
    return a + b

# Calling the function
greet()
greet_user("Eric")

result = add_numbers(5, 3)
print("5 + 3 = " + str(result))
