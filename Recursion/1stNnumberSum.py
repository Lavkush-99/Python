def sum(a):
    if(a==1):
        return 1
    else:
        return a+sum(a-1)
n=int(input("Enter number: "))
print("The sum of the 1st n number is: ",sum(n))