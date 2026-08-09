
# Abstraction - Abstraction is the process of hidding implementation details and showing only essentail features to the user.

class Car:
    def __init__(self):
        self.accelerator=False
        self.brk=False
        self.clutch=False

    def start(self):
        self.clutch=True
        self.accelerator=True
        self.brk=True
        print("Car stated\n Congratulations")
car1=Car()
car1.start()

