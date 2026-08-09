"""  n=4
      *
     * *
    * * *
   * * * *
    * * *
     * *
      *    """
n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(0,n-i):
        print("",end=" ");
    for k in range(0,i):
        print("*",end=" ");
    print()
for i in range(1,n):
    for j in range(0,i):
        print("",end=" ");
    for k in range(0,n-i):
        print("*",end=" ");
    print()
