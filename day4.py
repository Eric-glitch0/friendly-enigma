# Day 4: Loops - Keep asking for user profiles until they want to quit

while True:
    print("\n--- New Profile ---")

    name = input("What is your name")
    age = int(input("How old are you?"))
    fav_number = float(input("What is your favorite number?"))
    likes_python = input("Do you like python?(yes/no)").lower()

    # Print profile
    print("\n--- Your profile ---")
    print("Name:", name)
    print("Age:", age)
    print("Favorite Number:", fav_number)
    print("Likes Python:", likes_python)

    # Age category
    if age < 13:
        print("You are a child.")
    elif age < 18:
        print("You are a teenager.")
    elif age < 30:
        print("You are an adult.")
    else:
        print("You are supposed to be dead")

    # Python opinion
    if likes_python == "yes":
        print("Awesome! 👌")
    else:
        print("Get lost!😒")

    # Ask if they want to continue
    again = input("\nDo you want to enter another profile? (yes/no):")
    if again != "yes":
        print("Goodbye!")
        break 