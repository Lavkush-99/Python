
# Del keyword - use to delete object or object property.

class student:
    def __init__(self,name,balence):
        self.name=name
        self.balence=balence
s1=student("Lavkush Yadav",43000)
print("Before deleting name",s1.name)
print("only 1 property of class delete",s1.balence)
del (s1.name)
print("After deleting name",s1.name)  # s1.name property are deleted ,show it is not access.

