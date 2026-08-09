list=[4,6,8,9,1,3,2,0]
print(type(list))
for val in list:
 print(val)
str={"Lavkush","Sanjay","Khushboo","Jyoti"}
for el in str:
 print(el)

# when we need to print something after for loop then else use but it is not work when break keyword are used.
tup=(29,34,45,65,87,98)
for val in tup:
 print(val)
else:
 print("All is well")

for val in tup:
 print(val+1)
 break
else:
 print("End")