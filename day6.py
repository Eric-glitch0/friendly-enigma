# Program to store multiple profiles and save them to a file

profiles = []

while True:
    print("\n--- New Profile ---")

    name = input("What is your name?")
    age = int(input("How old are you?"))
    fav_number = float(input("What is your favorite number?"))
    likes_python = input("Do you like python?(yes/no)").lower()

    if age < 13:
        print("You are a child")
    elif age < 18:
        print("You are a teen")
    else:
        print("You are an adult")

    if likes_python == "yes":
        print("Good for you")
    else:
        print("Go to hell")

    # Create a profile dictionary

    profile = {
        "name":name,
        "age":age,
        "fav_number": fav_number,
        "likes_python": likes_python
    }    

    profiles.append(profile)

    again = input("Do you want to continue with another profile?(yes/no):").lower()
    if again != "yes":
        break

    # Save all profiles to a file
if profiles:    
    with open("profiles.txt","a") as file:
        for p in profiles:
            file.write(f"Name: {p['name']}, Age: {p['age']}, Favorite Number: {p['fav_number']}, Likes Python: {p['likes_python']}\n")

print("\nAll profiles have been saved to 'profile.txt'.")    