class Myself:
    @staticmethod          # not use of self and alwaays form inside the class.
    def information():
        print("Here i present because i want to make my self a better coder.\nBest luck for future.")
s1=Myself()         # object create.
s1.information()    # static method called.

# we can directly call the static method without creating object.

class About:
    name="Lavkush Yadav"
    @staticmethod
    def ReviewYourself():
        print("According to my side all are good but consistancy are leg.")
print(About.name)
About.ReviewYourself()