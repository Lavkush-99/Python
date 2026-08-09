
# Same attribute pass in class and object then (object>class)precedance.
class student:
  name="Lavkush Yadav"
  
  def __init__(self,name):
    self.name=name

s1=student("Sanjay Yadav")
print(s1.name)
print("Object name run because it prcedence are more then class.")

