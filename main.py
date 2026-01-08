from studentmanager import StudentManager
from student import Student

manager=StudentManager()

def main():
    while True:
        print("\n*** Student Management System ***")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = int(input("Enter your choice (1-5): "))

        if choice == 1:
            student_id = int(input("Enter Student ID: "))
            name = input("Enter Name: ").strip()
            age = int (input("Enter Age: "))
            class_no = int (input("Enter Class Number: "))
            section = input("Enter Section: ").strip()
            student = Student(student_id, name, age, class_no, section)
            manager.add_student(student)

        elif choice == 2:
            student_id = int(input("Enter Student ID to update: "))
            
            if(manager.check_student_exists(student_id)==False):
                continue
            
            
            print("Leave field blank if no change")
            
            name = input("Enter new Name: ").strip()
            age = int (input("Enter new Age: "))
            class_no = int (input("Enter new Class Number: "))
            section = input("Enter new Section: ").strip()
            updates = {}
            if name: updates["name"] = name
            if age: updates["age"] = age
            if class_no: updates["class_no"] = class_no
            if section: updates["section"] = section
            manager.update_student(student_id,updates)

        elif choice == 3:
            student_id = int (input("Enter Student ID to delete: "))
            manager.delete_student(student_id)

        elif choice == 4:
            manager.list_students()

        elif choice == 5:
            print("Exiting Student Management System. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
