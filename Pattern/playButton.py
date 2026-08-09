""" n=5
*
* *
*   *
* *
*        """

n=int(input("Enter number:"))
mid=n//2
for i in range(1,mid+2):
    print("*",end=" ")
    for j in range(1,2*i-2):
        print(" ",end="")
    if(i!=1):
     print("*",end=" ")
    print()
for i in range(1,mid+1):
   print("*",end=" ")
   for j in range(2,n-2*i):
      print(" ",end="")
   if(i!=mid):
    print("*",end=" ")
   print()