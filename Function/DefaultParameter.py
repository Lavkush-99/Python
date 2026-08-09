# when no value pass in the argument then in parameter can be assign an default value.

def multiple(a,b=4):  # first always give an non defauld value.
    product=a*b
    return product
x=int(input("Enter number x: "))

print("Answer the product of a,b : ",multiple(x))