class person1:
     __name="Sanjay Yadav"
     def __hello(self):
        print("Good morning bro")
        print(self.__name)
       
     def welcome(self):
        self.__hello()
           
p2=person1()
p2.welcome()
