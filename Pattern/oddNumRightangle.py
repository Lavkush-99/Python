"""  n=4
   1
   1 3
   1 3 5
   1 3 5 7   """

n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(1,2*i,2):
        print(j,end=" ")
    print()