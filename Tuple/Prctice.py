# Enter three books name by user and store it in a list.


book1=input("Enter book1: ")
book2=input("Enter book2 :")
book3=input("Enter book3 :")
list=[book1,book2,book3]
print("The three books store in list formet:",list)
print(type(list))

# An list ontain element are palindrome or not.

l0=input("Enter l0:")
l1=input("Enter l1:")
l2=input("Enter l2:")
list=[l0,l1,l2]
temp=list
print("list: ",list)
list1=list.reverse()
if(list1==temp):
    print("The list is an palindrome.")
else:
     print("The list is not an palindrome.")

    # count grade 'A' from an tuple

tup=('A','B','C','D','A','B','A','D','A','C','A')
print("Tuple:",tup)
print("In tuple the grade 'A' count is:",tup.count('A'))

# store alphabate from 'A' to 'D' in a list and sort them 'A' to 'D'.

lists=['d','c','A','B']
print("The alphabate: ",lists)
lists.sort()
print("After sort the Alphabate is:",lists)