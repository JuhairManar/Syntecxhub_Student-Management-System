from base import Person
from abc import ABC,abstractmethod,abstractclassmethod

class Student(Person):
    def __init__(self,id,name,age,class_no,section):
        super().__init__()
        self.__id=id
        self.__name=name
        self.__age=age
        self.__class_no=class_no
        self.__section=section
        
# ---------- Getters ----------
    def get_id(self):
        return self.__id

    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def get_class_no(self):
        return self.__class_no

    def get_section(self):
        return self.__section

    # ---------- Setters ----------
    def set_name(self, name):
        self.__name = name

    def set_age(self, age):
        self.__age = age

    def set_class_no(self, class_no):
        self.__class_no = class_no

    def set_section(self, section):
        self.__section = section

    # ---------- Abstract Method Implementation ----------
    def get_details(self):
        return (
            f"ID: {self.__id}, "
            f"Name: {self.__name}, "
            f"Age: {self.__age}, "
            f"Class: {self.__class_no}, "
            f"Section: {self.__section}"
        )

    # ---------- Serialization ----------
    def to_dict(self):
        return {
            "id": self.__id,
            "name": self.__name,
            "age": self.__age,
            "class_no": self.__class_no,
            "section": self.__section
        }

    @staticmethod
    def from_dict(data):
        return Student(
            data["id"],
            data["name"],
            data["age"],
            data["class_no"],
            data["section"]
        )

        
