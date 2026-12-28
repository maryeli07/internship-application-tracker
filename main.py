
import csv
import os

FILE_NAME = "internships.csv"

internships = []


# Load saved internships
def load_data():

    global internships

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME, "r", newline="") as file:

            reader = csv.DictReader(file)
            internships = list(reader)


# Save internships
def save_data():

    with open(FILE_NAME, "w", newline="") as file:

        fields = ["company", "role", "location", "deadline", "status"]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(internships)


# 1. Add Internship
def add_internship():

    print("\n--- Add Internship ---")

    company = input("Company name: ")
    role = input("Internship role: ")
    location = input("Location: ")
    deadline = input("Application deadline: ")

    record = {
        "company": company,
        "role": role,
        "location": location,
        "deadline": deadline,
        "status": "Interested"
    }

    internships.append(record)
    save_data()

    print("Internship added successfully!")


# 2. View All Internships
def view_internships():

    print("\n--- All Internships ---")

    if not internships:
        print("No internships found.")
        return

    for number, record in enumerate(internships, 1):

        print("\nInternship Number:", number)
        print("Company:", record["company"])
        print("Role:", record["role"])
        print("Location:", record["location"])
        print("Deadline:", record["deadline"])
        print("Status:", record["status"])


# 3. Search Internship
def search_internship():

    name = input("\nEnter company name: ").strip().lower()

    found = False

    for record in internships:

        if name in record["company"].lower():

            print("\nCompany:", record["company"])
            print("Role:", record["role"])
            print("Location:", record["location"])
            print("Deadline:", record["deadline"])
            print("Status:", record["status"])

            found = True

    if not found:
        print("Internship not found.")


# 4. Update Application Status
def update_status():

    name = input("\nEnter company name: ").strip().lower()

    for record in internships:

        if record["company"].lower() == name:

            print("\n1. Interested")
            print("2. Applied")
            print("3. Interview")
            print("4. Selected")
            print("5. Rejected")

            choice = input("Select new status: ")

            statuses = {
                "1": "Interested",
                "2": "Applied",
                "3": "Interview",
                "4": "Selected",
                "5": "Rejected"
            }

            if choice in statuses:

                record["status"] = statuses[choice]
                save_data()

                print("Status updated successfully!")

            else:
                print("Invalid status!")

            return

    print("Company not found!")


# 5. Delete Internship
def delete_internship():

    name = input("\nEnter company name to delete: ").strip().lower()

    for record in internships:

        if record["company"].lower() == name:

            internships.remove(record)
            save_data()

            print("Internship deleted successfully!")
            return

    print("Company not found!")


# Main Program
load_data()

while True:

    print("\n===== INTERNSHIP APPLICATION TRACKER =====")
    print("1. Add Internship")
    print("2. View All Internships")
    print("3. Search Internship")
    print("4. Update Application Status")
    print("5. Delete Internship")
    print("6. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_internship()

    elif choice == "2":
        view_internships()

    elif choice == "3":
        search_internship()

    elif choice == "4":
        update_status()

    elif choice == "5":
        delete_internship()

    elif choice == "6":
        print("\nThank you for using Internship Tracker!")
        break

    else:
        print("Invalid choice. Enter 1 to 6.")
