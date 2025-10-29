# Taxi Fare Calculation

# Function to calculate fare for each trip
def calculate_fare(distance):
    base_fare = 50
    fare_per_km = 10
    total = base_fare + (fare_per_km * distance)
    return total

print("----- Taxi Fare Calculation -----")

# Ask how many trips the user wants to enter
n = int(input("Enter number of trips: "))

if n == 0:
    print("No trips entered.")
else:
    trips = []
    for i in range(n):
        distance = float(input(f"Enter distance for trip {i+1} (in km): "))
        trips.append(distance)

    total_fare = 0
    print()
    for i, distance in enumerate(trips, start=1):
        fare = calculate_fare(distance)
        print(f"Trip {i}: ${fare}")
        total_fare += fare

    print(f"\nTotal Fare: ${total_fare}")
