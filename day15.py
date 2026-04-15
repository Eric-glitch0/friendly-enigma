# File Handling

# 1. Writing to a file (this will create a new file or overwrite if it exists)
with open("notes.txt", "w") as file:
    file.write("Hello! This is my first line in a file.\n")
    file.write("Python makes file handling easier!\n")

# 2. Reading file
with open("notes.txt", "r") as file:
    content = file.read()
    print("File Content:\n", content)

# 3. Appending to the file
with open("notes.txt", "a")as file:
    file.write("This line was added later.\n")

# 4. Reading again to confirm append
with open("notes.txt", "r") as file:
    print("\nUpdated File Content:\n", file.read())

