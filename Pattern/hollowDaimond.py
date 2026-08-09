"""   n=4
         *
       *   *
      *     *
     *       *
      *     *
       *  *
        *    """

n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(0,n-i):
        print(" ",end=" ")
    print("*",end=" ")
    for m in range(0,2*i-3):
        print(" ",end=" ")
    if(i!=1):
     print("*",end=" ")
    print()
for i in range(1,n):
    for j in range(0,i):
      print(" ",end=" ")
    print("*",end=" ")
    for k in range(0,7-2*i):
       print(" ",end=" ")
    if(i!=n-1):
     print("*",end=" ")
    print()