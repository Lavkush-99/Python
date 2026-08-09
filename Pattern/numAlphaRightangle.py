"""   n=4
   1
   A B
   1 2 3
   A B C D    """
n=int(input("enter number: "))
print()
for i in range(1,n+1):
   
        for j in range(1,i+1):
         if(i%2==0):
            print(chr(j+64),end=" ")
   
        for k in range(1,i+1):
            if(i%2!=0):
             print(k,end=" ")
        print()
