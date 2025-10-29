# Restaurant Menu Management

# Function to add a new item to the menu
def add_menu_item(menu, item):
    if item in menu:
        print(f"{item} is already on the menu.")
    else:
        menu.append(item)
        print(f"{item} added to the menu.")

# Function to remove an item from the menu
def remove_menu_item(menu, item):
    if item in menu:
        menu.remove(item)
        print(f"{item} removed from the menu.")
    else:
        print(f"{item} not found in the menu.")

# Function to check if an item is available
def check_item_availability(menu, item):
    if item in menu:
        print(f"{item} is available.")
    else:
        print(f"{item} is not available.")


initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
print("Initial Menu:", initial_menu)

add_item = "Tacos"
remove_item = "Salad"
check_item = "Pizza"

# Perform operations
add_menu_item(initial_menu, add_item)
remove_menu_item(initial_menu, remove_item)
check_item_availability(initial_menu, check_item)

# Display updated menu
print("Updated Menu:", initial_menu)
