n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(0,2*i-1,2):
        print(j,end=" ")
    print()