"""  n=5
     *
    * *
   * * * 
  *     *
 *       *   """

n=int(input("Enter number"))
mid=(n//2)+1
for i in range(1,n+1):
    for j in range(0,n-i):
        print(" ",end=" ")
    print("*",end=" ")
    
    if(i==mid):
        for j in range(0,2*i-3):
            print("*",end=" ")
          
    else:
     for k in range(0,2*i-3):
        print(" ",end=" ")
    if(i!=1):
     print("*",end="")
   
    print()
        