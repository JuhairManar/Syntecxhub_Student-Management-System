from abc import ABC,abstractmethod,abstractclassmethod

class Person(ABC):
    def __init__(self):
        pass
    
    @abstractmethod
    def get_details(self):
        pass