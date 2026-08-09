n=int(input("Enter number:"))
n1=str(n)
rev=n1[::-1]
if(n1==rev):
    print("Given number are palindrome.")
else:
    print("Not a palindromic number.")