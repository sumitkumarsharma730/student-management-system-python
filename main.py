"""
Author : Sumit Kumar Sharma
Course : B.Tech
Project : Student Management System
Language : Python
Date : 31-05-2026
"""

# ==========================================================
# PROJECT : STUDENT MANAGEMENT SYSTEM
# ==========================================================

"""
Problem Statement:

Create a console-based Student Management System using Python.

The program should allow the user to:

1. Add a student record
2. View all student records
3. Search a student using roll number
4. Delete a student record
5. Exit the program

Each student record should contain:
- Roll Number
- Name
- Branch
- CGPA

Concepts Used:
- Lists
- Dictionaries
- Loops
- Conditional Statements
- User Input / Output

Data Structure:

students = [
    {
        "roll": 101,
        "name": "Sumit",
        "branch": "CSE",
        "cgpa": 8.5
    }
]

Objective:

The purpose of this project is to understand how lists and
dictionaries can be used together to manage and manipulate
student records in Python.
"""

# List to store all student records
students = []

print("🎓 Welcome to Student Management System")

# Main program loop
while True:

    # Display menu
    print("\n========== MENU ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    print("==========================")

    # Take user's choice
    choice = input("Enter your choice (1-5): ")

    # ==================================================
    # ADD STUDENT
    # ==================================================
    if choice == "1":

        roll = int(input("Enter Roll Number: "))

        # Check if roll number already exists
        duplicate = False

        for student in students:
            if student["roll"] == roll:
                duplicate = True
                break

        if duplicate:
            print("❌ Student with this roll number already exists!")

        else:
            name = input("Enter Student Name: ").title()
            branch = input("Enter Branch: ").upper()
            cgpa = float(input("Enter CGPA: "))

            # Create a dictionary for one student
            student = {
                "roll": roll,
                "name": name,
                "branch": branch,
                "cgpa": cgpa
            }

            # Add student dictionary to list
            students.append(student)

            print("✅ Student added successfully!")

    # ==================================================
    # VIEW ALL STUDENTS
    # ==================================================
    elif choice == "2":

        if len(students) == 0:
            print("❌ No student records available.")

        else:
            print("\n📋 STUDENT RECORDS")

            for index, student in enumerate(students, start=1):

                print(f"\nStudent {index}")
                print(f"Roll Number : {student['roll']}")
                print(f"Name        : {student['name']}")
                print(f"Branch      : {student['branch']}")
                print(f"CGPA        : {student['cgpa']}")

    # ==================================================
    # SEARCH STUDENT
    # ==================================================
    elif choice == "3":

        search_roll = int(input("Enter Roll Number to Search: "))

        found = False

        for student in students:

            if student["roll"] == search_roll:

                print("\n✅ Student Found")
                print(f"Roll Number : {student['roll']}")
                print(f"Name        : {student['name']}")
                print(f"Branch      : {student['branch']}")
                print(f"CGPA        : {student['cgpa']}")

                found = True
                break

        if not found:
            print("❌ Student not found!")

    # ==================================================
    # DELETE STUDENT
    # ==================================================
    elif choice == "4":

        delete_roll = int(input("Enter Roll Number to Delete: "))

        found = False

        for student in students:

            if student["roll"] == delete_roll:

                students.remove(student)

                print("✅ Student record deleted successfully!")

                found = True
                break

        if not found:
            print("❌ Student not found!")

    # ==================================================
    # EXIT PROGRAM
    # ==================================================
    elif choice == "5":

        print("\nThank you for using Student Management System. 👋")
        break

    # ==================================================
    # INVALID CHOICE
    # ==================================================
    else:

        print("❌ Invalid choice! Please enter a number between 1 and 5.")