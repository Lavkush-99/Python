str=input("Enter string: ")
rev=""
for ch in str:
    rev=ch+rev
print("The reverse string is :",rev)
if(rev==str):
    print("string are palindrome.")
    print("congratulations you reach at the point.")
else:
    print("string are not an palindrome.")