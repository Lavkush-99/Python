
# create account clsdd with 2 attributes-balence,account no. and create method for debit,cedit.
# And print the balence.

class Account:
    def __init__(self,bal,accNo):
        self.balence=bal
        self.accountNo=accNo

    def Debit(self,DebMoney):
        self.balence-=DebMoney
        print("Rs.",DebMoney,"was debited in accNo.5911xxxx.")
        print("Total balence =",self.get_balence())
    def Credit(self,CredMoney):
        self.balence+=CredMoney
        print("Rs.",CredMoney,"was Debited in accNo.5911xxxx")
        print("Total balence =",self.get_balence())

    def get_balence(self):
        return self.balence

acc1=Account(40000,59118700683)
acc1.Debit(1000)
acc1.Credit(3000)
