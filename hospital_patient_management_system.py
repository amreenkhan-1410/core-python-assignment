# Hospital Patient Management System

# Function to add a new patient
def add_patient(patients):
    name = input("Enter patient name: ")
    age = int(input("Enter patient age: "))
    disease = input("Enter disease: ")
    patients.append({"Name": name, "Age": age, "Disease": disease})
    print("Patient record added successfully.\n")

# Function to display all patients
def display_patients(patients):
    if not patients:
        print("No patient records found.\n")
    else:
        print("\nList of Patients:")
        for patient in patients:
            print(f"Name: {patient['Name']}, Age: {patient['Age']}, Disease: {patient['Disease']}")
        print()

# Function to search patients by disease
def search_by_disease(patients, disease):
    result = [p["Name"] for p in patients if p["Disease"].lower() == disease.lower()]
    if result:
        print(f"Patients with {disease}: {result}\n")
    else:
        print(f"No patients found with disease: {disease}\n")



patients = []

while True:
    print("----- Hospital Patient Management System -----")
    print("1. Add Patient Record")
    print("2. Display All Patients")
    print("3. Search Patients by Disease")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        add_patient(patients)

    elif choice == '2':
        display_patients(patients)

    elif choice == '3':
        disease = input("Enter disease to search: ")
        search_by_disease(patients, disease)

    elif choice == '4':
        print("Exiting the system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.\n")
