"""   n=3
         A B C
         A B C
         A B C
"""

n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(1,n+1):
        print(chr(j+64),end=" ")
    print()