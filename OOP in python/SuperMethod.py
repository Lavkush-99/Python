
# Super Method- use to access method of perent class.

class Car:
    def __init__(self,type):
        self.type=type

   # @staticmethod
    def start(self):
        print("car started.")
   # @staticmethod
    def stop(self):
        print("car stoped.")
class Lambor(Car):
        def __init__(self,name,type):
         super().__init__(type)
         super().start()
         
car1= Lambor("mercidies","Electric")
print(car1.type)
car1.start()