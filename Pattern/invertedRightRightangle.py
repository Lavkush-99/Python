n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(0,i-1):
        print(" ",end=" ")
    for k in range(0,n+1-i):
        print("*",end=" ")
    print()