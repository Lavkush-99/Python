# conversion are two type 1. conversion type-Automaticlly occur 2. type casting-need to do manual

a=5
b=4.234
sum= a+b            # Here one integer value and one float value automatic add and form an float value.
print(" Conversion type Sum:",sum)

x=4
y="9"
y=int("9")            # Here one value are integer and another are string which are not suport to add both.
                      # So manually convert string to integr by type casting method.
sum=x+y
print("Type casting Sum:",sum)