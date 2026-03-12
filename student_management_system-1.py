
import csv
import os

FILE_NAME = "students.csv"


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) == 3:
                        student = Student(row[0], row[1], row[2])
                        self.students.append(student)

    def save_students(self):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            for student in self.students:
                writer.writerow([student.student_id, student.name, student.grade])

    def add_student(self):
        student_id = input("Enter Student ID: ")

        for s in self.students:
            if s.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ")
        grade = input("Enter Grade: ")

        student = Student(student_id, name, grade)
        self.students.append(student)
        self.save_students()

        print("Student added successfully.")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\nStudent List")
        print("----------------------------")

        for s in self.students:
            print("ID:", s.student_id, "| Name:", s.name, "| Grade:", s.grade)

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for s in self.students:
            if s.student_id == student_id:
                s.name = input("Enter new name: ")
                s.grade = input("Enter new grade: ")
                self.save_students()
                print("Student updated.")
                return

        print("Student not found.")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_students()
                print("Student deleted.")
                return

        print("Student not found.")


def menu():
    manager = StudentManager()

    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            manager.update_student()

        elif choice == "4":
            manager.delete_student()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
