
# Encapsulation - Encapsulation is the process of wrappping data and methods into a single class
#  and restricting direct access to data using private variable.


class Student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks    # private variable

    def get_marks(self):
            return self.__marks
        
s1=Student("Lavkush",90)
print(s1.name)
print(s1.get_marks())

