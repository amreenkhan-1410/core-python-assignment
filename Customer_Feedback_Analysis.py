# Customer Feedback Analysis

# Function to calculate positive feedback percentage
def calculate_positive_feedback(ratings):
    if not ratings:
        return "No ratings available."
    
    total = len(ratings)
    positive = sum(1 for r in ratings if r >= 4)
    percentage = (positive / total) * 100
    return f"Positive Feedback: {percentage:.1f}%"


# -----------------------------
# Main Program

print("----- Customer Feedback Analysis -----")

# Ask how many customers gave feedback
n = int(input("Enter number of customer ratings: "))

ratings = []
if n == 0:
    print("No ratings available.")
else:
    for i in range(n):
        while True:
            try:
                rating = int(input(f"Enter rating {i+1} (1-5): "))
                if 1 <= rating <= 5:
                    ratings.append(rating)
                    break
                else:
                    print("Please enter a valid rating between 1 and 5.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 5.")

    # Calculate and display result
    result = calculate_positive_feedback(ratings)
    print(result)
