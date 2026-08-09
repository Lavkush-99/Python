# method are written inside the class and in the method always self parameter pass.

class doctor:
    college="Nandini nager pharmecy college nawabganj gonda."

    def __init__(self,name,rollNo,brother):        # constructor - here all attribute represent
     self.name=name
     self.rollNo=rollNo
     self.brother=brother
    def information(self):                          # method - do some work
       print("Welcome",self.name)
    def collegeName(self):                          # method
       print("College name",self.college)

s1=doctor("Lavkush",29,"Sanjay Yadav")               # object
print(s1.name,s1.rollNo)
print(s1.college)



