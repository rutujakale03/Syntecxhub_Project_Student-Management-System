import json
import os


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    FILE_NAME = "students.json"

    def __init__(self):
        self.students = []
        self.load_students()

    # Load students from JSON file
    def load_students(self):
        if os.path.exists(self.FILE_NAME):
            try:
                with open(self.FILE_NAME, "r") as file:
                    data = json.load(file)

                self.students = [
                    Student(
                        student["id"],
                        student["name"],
                        student["grade"]
                    )
                    for student in data
                ]

            except (json.JSONDecodeError, FileNotFoundError):
                self.students = []

    # Save students to JSON file
    def save_students(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump(
                [student.to_dict() for student in self.students],
                file,
                indent=4
            )

    # Check whether ID already exists
    def id_exists(self, student_id):
        return any(
            student.student_id == student_id
            for student in self.students
        )

    # Add student
    def add_student(self):
        print("\n--- Add Student ---")

        student_id = input("Enter Student ID: ").strip()

        if not student_id:
            print("Student ID cannot be empty.")
            return

        if self.id_exists(student_id):
            print("Error: Student ID already exists.")
            return

        name = input("Enter Student Name: ").strip()

        if not name:
            print("Student name cannot be empty.")
            return

        grade = input("Enter Grade: ").strip()

        if not grade:
            print("Grade cannot be empty.")
            return

        student = Student(student_id, name, grade)
        self.students.append(student)
        self.save_students()

        print("Student added successfully!")

    # Update student
    def update_student(self):
        print("\n--- Update Student ---")

        student_id = input("Enter Student ID: ").strip()

        for student in self.students:
            if student.student_id == student_id:

                name = input(
                    f"Enter new name [{student.name}]: "
                ).strip()

                grade = input(
                    f"Enter new grade [{student.grade}]: "
                ).strip()

                if name:
                    student.name = name

                if grade:
                    student.grade = grade

                self.save_students()

                print("Student updated successfully!")
                return

        print("Student not found.")

    # Delete student
    def delete_student(self):
        print("\n--- Delete Student ---")

        student_id = input("Enter Student ID: ").strip()

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()

                print("Student deleted successfully!")
                return

        print("Student not found.")

    # List students
    def list_students(self):
        print("\n--- Student Records ---")

        if not self.students:
            print("No student records found.")
            return

        print("-" * 55)
        print(f"{'ID':<15}{'Name':<25}{'Grade':<15}")
        print("-" * 55)

        for student in self.students:
            print(
                f"{student.student_id:<15}"
                f"{student.name:<25}"
                f"{student.grade:<15}"
            )

        print("-" * 55)


def main():
    manager = StudentManager()

    while True:
        print("\n================================")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")
        print("================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.update_student()

        elif choice == "3":
            manager.delete_student()

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()