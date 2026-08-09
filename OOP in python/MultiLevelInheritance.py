
# Multi-level Inheritance it follow hierarcy chil1 call par1 and par1 call par2 and so on.

class Car:
    @staticmethod
    def start():
        print("Car started.")
        print("It covered 5km distance at a moment.")
    @staticmethod
    def stop():
        print("Car stoped.")
        print("Congratulation to complete this journey.")
class bolero(Car):
    def __init__(self,brand):
        self.brand=brand
class maruti(bolero):
    def __init__(self,type):
        self.type=type

car1=maruti("CNG")
car1.start()
print("Type",car1.type)
car2=bolero("Mahindra")
print("Brand",car2.brand)
car2.stop()