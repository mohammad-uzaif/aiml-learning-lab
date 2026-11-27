# Initialize an empty dictionary
student_marks = {}

while True:
    print("\n--- MENU ---")
    print("A - Add a student")
    print("B - Update marks")
    print("C - Search for a student")
    print("D - Display all students and marks")
    print("E - Exit")

    choice = input("Enter your choice (A/B/C/D/E): ").upper()

    if choice == "A":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student_marks[name] = marks
        print(f"Student '{name}' added successfully.")

    elif choice == "B":
        name = input("Enter student name to update marks: ")
        if name in student_marks:
            marks = int(input("Enter new marks: "))
            student_marks[name] = marks
            print(f"Marks for '{name}' updated successfully.")
        else:
            print("Student not found!")

    elif choice == "C":
        name = input("Enter student name to search: ")
        if name in student_marks:
            print(f"Student: {name} | Marks: {student_marks[name]}")
        else:
            print("Student not found!")

    elif choice == "D":
        if student_marks:
            print("\nAll Student Records:")
            for name, marks in student_marks.items():
                print(f"Name: {name}, Marks: {marks}")
        else:
            print("No records found.")

    elif choice == "E":
        print("Exiting program.")
        break

    else:
        print("Invalid choice! Please select A, B, C, D, or E.")