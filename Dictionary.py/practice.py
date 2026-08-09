# Enter 3 subject mark by user and store in dic .Start with empty dic.
mark={}
x=int(input("Enter phy : "))
mark.update({"phy ":x})
y=int(input("Enter chem : "))
mark.update({"chem":y})
z=input("Enter math : ")
mark.update({"math":z})
print("The mark of three subject is :",mark)
