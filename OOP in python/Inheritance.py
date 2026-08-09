class Car:
    @staticmethod
    def start():
        print("Car started.\n Best of luck.")
        print("It covered 5km distance at a moment.")
    @staticmethod
    def stop():
        print("Car stoped.\nCongratulatios for Drive safe journey.")

class Model(Car):          # here we inherit car class in model class so model are child and car are parent.All property of car can easily access in model.
    def __init__(self,name):  # constructor
        self.name=name

car1=Model("Lamborginni")
print(car1.name)
car1.start()
car1.stop()
