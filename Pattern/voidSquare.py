n=int(input("Enter number:\t"))
if n>0:
 for i in range(1,n+1):
    for j in range(1,n+1):
        if(i==1 or i==n or j==1 or j==n):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
else:
   print("Entr number is not an valid number.Please re-enter the number.")