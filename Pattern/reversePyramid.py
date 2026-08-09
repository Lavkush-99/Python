"""   n=4
    * * * *
     * * *
      * *
       *         """
n=int(input("Enter number: "))
print()
if(n>0):
 for i in range(1,n+1):
    for j in range(1,i):
        print(" ",end=" ");
    for j in range(0,n-i+1):
        print(" * ",end=" ");
    print()
else:
   print("Please enter a valid number.");

