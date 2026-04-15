# day10 functions

# A simple function
def greet():
    print("Hello, welcome to coding!")

# Calling the function
greet()

# Function with parameters
def greet_person(name):
    print("Hello " + name + "!")
    
greet_person("Eric")
greet_person("Anna")

# Function with return value
def add_numbers(a,b):
    result = a + b
    return result

sum1 = add_numbers(5, 10)
sum2 = add_numbers(20, 30)

print("First sum: " + str(sum1))
print("Second sum: "+ str(sum2))
