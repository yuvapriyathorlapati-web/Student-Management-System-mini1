import json
import os

FILE_NAME = "students.json"


# =====================================
# LOAD STUDENT RECORDS
# =====================================
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# =====================================
# SAVE STUDENT RECORDS
# =====================================
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# =====================================
# CALCULATE GRADE
# =====================================
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# =====================================
# ADD STUDENT
# =====================================
def add_student():

    students = load_students()

    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ")

    if any(s["id"] == student_id for s in students):
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Student Course: ")
    marks = float(input("Enter Student Marks: "))

    if age <= 0 or not 0 <= marks <= 100:
        print("Invalid age or marks!")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks,
        "grade": calculate_grade(marks)
    }

    students.append(student)

    save_students(students)

    print("\nStudent Added Successfully!")


# =====================================
# VIEW STUDENTS
# =====================================
def view_students():

    students = load_students()

    print("\n--- ALL STUDENTS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:

        print("\nStudent ID:", student["id"])
        print("Student Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])
        print("Grade:", student["grade"])


# =====================================
# SEARCH STUDENT
# =====================================
def search_student():

    students = load_students()

    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found!")

            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Marks:", student["marks"])
            print("Grade:", student["grade"])

            return

    print("Student Not Found!")


# =====================================
# UPDATE STUDENT
# =====================================
def update_student():

    students = load_students()

    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("Student Found!")

            name = input("Enter New Name: ")
            age = int(input("Enter New Age: "))
            course = input("Enter New Course: ")
            marks = float(input("Enter New Marks: "))

            if age <= 0 or not 0 <= marks <= 100:
                print("Invalid age or marks!")
                return

            student["name"] = name
            student["age"] = age
            student["course"] = course
            student["marks"] = marks
            student["grade"] = calculate_grade(marks)

            save_students(students)

            print("Student Updated Successfully!")

            return

    print("Student Not Found!")


# =====================================
# DELETE STUDENT
# =====================================
def delete_student():

    students = load_students()

    print("\n--- DELETE STUDENT ---")

    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            save_students(students)

            print("Student Deleted Successfully!")

            return

    print("Student Not Found!")


# =====================================
# MAIN MENU
# =====================================
def main():

    while True:

        print("\n====================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("\nThank You!")
            print("Exiting Student Management System.")
            break

        else:
            print("Invalid Choice! Try Again.")


# =====================================
# PROGRAM EXECUTION
# =====================================
if __name__ == "__main__":
    main()