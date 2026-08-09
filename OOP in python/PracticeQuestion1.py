# create student class that take name and mark of 3 subject as argument in constructor.

class student:
    def __init__(self,name,mark1,mark2,mark3):
        self.name=name
        self.mark_phy=mark1
        self.mark_chem=mark2
        self.mark_math=mark3
    def avg_mark(self):
        print("The average of the marks: ",(self.mark_phy+self.mark_chem+self.mark_math)/3)

s1=student("Lavkush",29,38,43)
print("Name: ",s1.name)
print("Mark in physics: ",s1.mark_phy)
print("Mark in chemistry: ",s1.mark_chem)
print("Mark in Maths: ",s1.mark_math)
s1.avg_mark()