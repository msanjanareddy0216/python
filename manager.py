import json

FILE_NAME = "students.json"


# Load students from JSON file
def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


# Save students to JSON file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add student
def add_student(students):
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# Search student
def search_student(students):
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print(student)
            return

    print("Student not found!")


# Update student
def update_student(students):
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter new name: ")
            student["course"] = input("Enter new course: ")
            student["marks"] = float(input("Enter new marks: "))

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student(students):
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found!")


# Display all students
def display_students(students):
    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        print(student)


# Main program
students = load_students()

while True:

    print("\n--- Student Data Manager ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        search_student(students)

    elif choice == "3":
        update_student(students)

    elif choice == "4":
        delete_student(students)

    elif choice == "5":
        display_students(students)

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!") 