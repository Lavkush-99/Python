set=set()                           # Empty set
print("Initial set: ",set)
set.add(4)                         # Add some number,character,string.
set.add(7)
set.add("Lavkush")
print("Now set : ",set)
set.remove(7)                     # Remove value from set.
set.remove(4)
print("Again set : ",set)
print("Pop value : ",set.pop())  # pop also delette the element randomly because not take any argument and error show when set are empty.
set.clear()
print("After clear the set is : ",set)
set1={1,3,5}
set2={5,6,8}
print("The union of the both set is:",set1.union(set2))
print("The intersection of the both set is: ",set1.intersection(set2))