# E-Commerce Cart System 

def calculate_total(cart_items):
    # Check if cart is empty
    if not cart_items:
        return "Your cart is empty."

    # Calculate total price
    total_price = sum(cart_items.values())

    # Apply 10% discount if more than 5 items
    if len(cart_items) > 5:
        discount = total_price * 0.10
        total_price -= discount
        return f"Total Price after 10% discount: ₹{total_price:.2f}"
    else:
        return f"Total Price: ₹{total_price:.2f}"


# Main program
cart_items = {}

# Ask user for number of items
n = int(input("Enter number of items in your cart: "))

if n == 0:
    print("Your cart is empty.")
else:
    for i in range(n):
        item = input(f"Enter item {i+1} name: ")
        price = float(input(f"Enter price of {item}: "))
        cart_items[item] = price

    # Call function and print total
    print(calculate_total(cart_items))
