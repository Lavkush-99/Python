"""   n=5
   *     *
    *  *
     *
   *  *
 *     *  """
n=int(input("Enter number: "))
print()
if(n>0):
 for i in range(1,n+1):
    for j in range(1,n+1):
      if((i==j) or (i+j)==(n+1)):
        print("*",end=" ");
      else:
       print(" ",end=" ");
    print()
else:
   print("Please enter a valid number.");