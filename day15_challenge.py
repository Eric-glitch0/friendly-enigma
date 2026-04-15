name = input("Enter your Name:")
age = input("Enter your Age:")

with open("user.txt", "a")as file:
    file.write(f"Name: {name}, Age: {age}\n")

print("✅ User info saved successfully!")

print("\nLst of all users:")
with open("user.txt", "r") as file:
    content = file.read()
    print(content)
    