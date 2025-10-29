#  Movie Ticket Booking System 

# Function to book a seat
def book_seat(booked_seats, total_seats, seat_number):
    if seat_number < 1 or seat_number > total_seats:
        print(" Invalid seat number!")
    elif seat_number in booked_seats:
        print(f" Seat {seat_number} is already booked.")
    else:
        booked_seats.append(seat_number)
        print(f"Seat {seat_number} booked successfully!")

# Function to cancel a booked seat
def cancel_seat(booked_seats, seat_number):
    if seat_number in booked_seats:
        booked_seats.remove(seat_number)
        print(f" Seat {seat_number} has been canceled.")
    else:
        print(f"️ Seat {seat_number} is not booked, so it cannot be canceled.")

# Function to display available seats
def show_available_seats(total_seats, booked_seats):
    available = [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]
    print("\n️ Available seats:", available)
    return available


print("Welcome to the Movie Ticket Booking System ")

total_seats = int(input("Enter total number of seats: "))
booked_seats = []

while True:
    print("\n--- MENU ---")
    print("1. Book a Seat")
    print("2. Cancel a Seat")
    print("3. Show Available Seats")
    print("4. Show Booked Seats")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        seat_number = int(input("Enter seat number to book: "))
        book_seat(booked_seats, total_seats, seat_number)

    elif choice == '2':
        seat_number = int(input("Enter seat number to cancel: "))
        cancel_seat(booked_seats, seat_number)

    elif choice == '3':
        show_available_seats(total_seats, booked_seats)

    elif choice == '4':
        print("\n🎫 Booked Seats:", booked_seats if booked_seats else "None")

    elif choice == '5':
        print("\n Thank you for using the Movie Ticket Booking System!")
        break

    else:
        print(" Invalid choice! Please try again.")
