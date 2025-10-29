# Classroom Performance Tracker 

# Function to calculate average marks
def calculate_average(marks):
    return sum(marks) / len(marks)

# Function to find top performer
def find_top_performer(students):
    averages = {}
    
    # Calculate average for each student
    for name, marks in students.items():
        averages[name] = round(calculate_average(marks), 2)
    
    # Identify student with the highest average
    top_student = max(averages, key=averages.get)
    
    return averages, top_student


students = {}

# Get number of students
n = int(input("Enter number of students: "))

# Take student names and marks as input
for i in range(n):
    name = input(f"\nEnter name of student {i+1}: ")
    marks = list(map(float, input(f"Enter marks of {name} separated by space: ").split()))
    students[name] = marks

# Calculate averages and top performer
averages, top_performer = find_top_performer(students)

# Display results
print("\n Average Marks of Students:")
for name, avg in averages.items():
    print(f"{name}: {avg}")

print(f"\nTop Performer: {top_performer}")
