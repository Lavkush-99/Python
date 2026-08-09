# print list using for loop.
list=[1,4,9,16,25,36,49,64,81,100]
for el in list:
    print(el)

# search number in tup.

x=98
tup=(4,34,54,76,87,98,2,32)
idx=0
for val in tup:
    if(val==x):
        print("We get our desire index: ",idx)
    idx +=1