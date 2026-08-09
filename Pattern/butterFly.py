"""   n=4
 *             *
 * *         * *
 * * *     * * *
 * * * * * * * *
 * * * * * * * *
 * * *     * * *
 * *         * *
 *             *     """
n=int(input("Enter number: "))
print()
for i in range(1,n+1):
    for j in range(0,i):
        print("*",end=" ");
    for k in range(2*(n-i)):
        print(" ",end=" ");
    for x in range(0,i):
        print("*",end=" ");
    print()
for i in range(n,0,-1):
    for j in range(0,i):
        print("*",end=" ");
    for k in range(2*(n-i)):
        print(" ",end=" ");
    for x in range(0,i):
        print("*",end=" ");
    print()
