"""   n=3 
        1 2 3
        1 2 3
        1 2 3
"""

n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(1,n+1):
        print(j,end=" ")
    print()