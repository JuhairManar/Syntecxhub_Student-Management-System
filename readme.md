Student Management System

This is a simple Student Management System built in Python, designed to allow the management of student records. The system provides functionalities such as adding, updating, deleting, and listing student information. The data is persisted using a JSON file, and object-oriented principles are used to design the system.

Features:

Add a student: Add a new student with details like ID, name, age, class number, and section.

Update student information: Update student details like name, age, class number, and section.

Delete a student: Remove a student from the system by their ID.

List all students: Display a list of all students with their details.

Technologies Used:

Python 3.x

JSON for data storage

unittest for unit testing

Installation
Prerequisites:

Python 3.x should be installed on your machine.

To clone the project and get started:

Clone the repository:

git clone https://github.com/JuhairManar/Syntecxhub_Student-Management-System.git

Navigate to the project directory:

cd student-management-system

student-management-system/
├── student.py            # Contains the Student class
├── studentmanager.py     # Contains the StudentManager class for managing students
├── base.py               # Base class (inherited by Person)
├── students.json         # JSON file to store student data
├── main.py               # Entry point for the application
└── test_studentmanager.py  # Unit tests for the StudentManager class


Usage
1. Running the Application:

To run the Student Management System, use the following command:

python main.py

This will start a loop that will prompt you with a menu. You can choose from the following options:

1. Add Student: Add a new student with their details.

2. Update Student: Update the details of an existing student.

3. Delete Student: Remove a student from the system.

4. List Students: Display a list of all students.

5. Exit: Exit the program.