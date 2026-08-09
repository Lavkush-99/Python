class student:
    def __init__(self):                         # default constructor - when we form an class we create object from it then 
                                                # An constructor(def__init__(self)) form and executed.
        print("Myself berief introduction.") # without call the print function  run because constructor autometic run .

s1=student()    # object

class Adult:
    def __init__(self,fullName,district,college):         #parameterized constructors: can be pass muultiple parameter.
        self.name=fullName
        self.college=college
        self.district=district
        print("College informaton.\n")

s2=Adult("Lavkush Yadav","Gonda","Dr. Ambedkar institute of technology for divyangjan kanpur")  # object for class students
print("Myself",s2.name,end=" ")
print("From",s2.district)
print("Currently I am pursuring my B.Tech degree from  ",s2.college)
print("I am very happy to share my information through coding.")
