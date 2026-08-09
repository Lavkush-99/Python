
# Private - defined within the class outsdie no any one can access.We can make method and variable also private.

class Account:
    def __init__(self,accNo,accPas):
        self.accNo=accNo
        self.__accPas=accPas

acc=Account("59118700683","abc@123")
print(acc.accNo)
# print(acc.__accPas)                         pasword are safe and not accessible outside of the class.

# But we can access make method inside the class and call it from outside of the class we get pasword.

class Account1:
    def __init__(self,accNo,accPas):
        self.accNo=accNo
        self.__accPas=accPas
    def get_pas(self):
       return self.__accPas

acc=Account1("93118700683","abc@123")
print(acc.accNo)
print(acc.get_pas())







