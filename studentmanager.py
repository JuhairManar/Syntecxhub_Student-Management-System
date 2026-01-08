import json
import os
from base import Person
from student import Student

DATA_FILE = "students.json"

class StudentManager(Person):
    def __init__(self):
        super().__init__()
        self.__students={}
        self.__load_students()
        
    def __load_students(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE,"r") as file:
                try:
                    data=json.load(file)
                    for items in data:
                        student=Student.from_dict(items)
                        self.__students[student.get_id()]=student
                except json.JSONDecodeError:
                    self.__students={}
                    
    def __save_students(self):
        with open(DATA_FILE,"w") as file:
            json.dump(
                [sd.to_dict() for sd in self.__students.values()],
                file,
                indent=4
            )
    
    def add_student(self,student):
        if student.get_id() in self.__students:
            print(f"Error - Student Id '{student.get_id()}' already exist")
            return False
        
        self.__students[student.get_id()]=student
        self.__save_students()
        
        print("Student added successfully")
        
        return True
    
    
    def check_student_exists(self,student_id):
        student=self.__students.get(student_id)
        
        if not student:
            print(f"Student id no.'{student_id}' not found")
            return False
        
        return True
        
    def update_student(self,student_id,studentp):
        student=self.__students.get(student_id)
        
        if "name" in studentp:
            student.set_name(studentp["name"])
        if "age" in studentp:
            student.set_age(studentp["age"])
        if "class_no" in studentp:
            student.set_class_no(studentp["class_no"])
        if "section" in studentp:
            student.set_section(studentp["section"])
            
        self.__save_students()
        print(f"Student '{student_id}' updated successfully.")
        return True
    
    def delete_student(self,student_id):
        if student_id not in self.__students:
            print(f"Student id '{student_id}' not found")
            return False
        
        del self.__students[student_id]
        self.__save_students()
        print("Student deleted successfully")
        return True
    
    
    def list_students(self):
        if not self.__students:
            print("No students found.")
            return
        print(f"{'ID':<10}{'Name':<20}{'Age':<5}{'Class':<10}{'Section':<10}")
        print("-" * 60)
        for student in self.__students.values():
            print(f"{student.get_id():<10}{student.get_name():<20}{student.get_age():<5}"
                  f"{student.get_class_no():<10}{student.get_section():<10}")
        print("-" * 60)
        
    def get_details(self):
        pass
                