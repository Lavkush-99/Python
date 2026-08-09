tup=(3,5,7,9,8,4,1,2,4)
n=len(tup)
x=int(input("Enter number x: "))
i=0
while i<n:
    if(tup[i]==x):
        print("Found at index: ",i)
    else:
        print("Finding....")
    i+=1