# --- Working with lists and functions ---

# Functions to display all items in a list
def display_items(items):
    for item in items:
        print("- " + item) 

# Functions to display all items to a list 
def add_item(items, new_item):
    items.append(new_item)

# Start with an empty shopping list
shopping_list = []

# Add some items
add_item(shopping_list, "Apples")
add_item(shopping_list, "Milk")
add_item(shopping_list, "Bread")

# Display your list 
print("Your shopping list.")
display_items(shopping_list)