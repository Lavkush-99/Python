def palin(n):
    n1=str(n)
    rev=n1[::-1]
    if(n1==rev):
        print("Enter number are an palindrome.")
    else:
        print("Enter number are not an palindrome.")

n=int(input("Enter number:"))
palin(n)