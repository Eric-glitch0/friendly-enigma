# Day 5: Store multiple profiles using lists & dictinaries

profiles = [] # list to store all profiles

while True:
    print("\n--- New profile ---")

    # Create a new profile dictionary
    profile = {}
    profile["Name"] = input("What is your name?")
    profile["Age"] = int(input("How old are you?"))
    profile["fav_number"] = float(input("What is your favorite number?"))
    profile["likes_python"] = input("Do you like python?")
    
    # Funny reaction
    if profile["likes_python"] == "yes":
        print("Awesome! 👌")
    else:
        print("FYU...🐍")

    # Add this profile to the list
    profiles.append(profile)

    # Ask if they want to continue
    again = input("\nDo you want to enter another profile? (yes/no)").lower()
    if again != "yes":
        break

# After quitting, print all profiles
print("\n--- All Profiles Entered ---")
for p in profiles:
    print(f"Name: {p['Name']}, Age: {p['Age']}, Favorite number: {p['fav_number']}, Likes Python: {p['likes_python']},")
