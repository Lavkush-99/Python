def fact(a):
    fact=1
    for val in range(1,a+1):
        fact*=val
    return fact
n=int(input("Enter number n: "))
print("The factorial of the number n is : ",fact(n))

