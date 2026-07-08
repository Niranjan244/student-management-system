import json
students = []
def save_data():
    with open("students.json", "w") as file:
        json.dump(students, file)

def load_data():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []


def add_student():
    roll_no = int(input("Enter roll number: "))
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))
    
    student = {"roll_no": roll_no, "name": name, "marks": marks}
    students.append(student)
    save_data()
    print(f"Student {name} added successfully!\n")

def view_students():
    if len(students) == 0:
        print("No students found.\n")
        return
    
    for student in students:
        print(f"Roll No: {student['roll_no']}, Name: {student['name']}, Marks: {student['marks']}")
    print()

def search_student():
    roll_no = int(input("Enter roll number to search: "))
    
    for student in students:
        if student['roll_no'] == roll_no:
            print(f"Found -> Roll No: {student['roll_no']}, Name: {student['name']}, Marks: {student['marks']}\n")
            return
    
    print("Student not found.\n")

def update_student():
    roll_no = int(input("Enter roll number to update: "))
    
    for student in students:
        if student['roll_no'] == roll_no:
            new_marks = float(input(f"Enter new marks for {student['name']}: "))
            student['marks'] = new_marks
            save_data()
            print("Student updated successfully!\n")
            return
    
    print("Student not found.\n")

def delete_student():
    roll_no = int(input("Enter roll number to delete: "))
    
    for student in students:
        if student['roll_no'] == roll_no:
            students.remove(student)
            save_data()
            print("Student deleted successfully!\n")
            return
    
    print("Student not found.\n")

def main():
    load_data()
    while True:
        print("----- Student Management System -----")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        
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
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

main()