mark=[20,40,50,60,70,35,89,45,68]
print("Mark",mark)
print("The number between index 2-7 is:",mark[2:8])  # slice rule follow here.

# List built-in function

age= [12,14,16,18,20]
print("Age:",age)
age.append(10)                   # At the last of the list an age added.
print("In the last an new age append :",age)
age.sort()                              # Sort an list in ascending order number,charecter also.
print("The sorted list in ascending order is :",age)
age.sort(reverse=True)                   # Sort an list in descending order number,charecter also.
print("The decending order list is :",age)
age.reverse()                              # Reverse the list .
print("The reverse order list is:",age)
age.insert(1,30)                            # At index of 1 put value 30 and after it value after it.
print("After insertion list:",age)
age.remove(12)                              # Remove 12 from the list.
print("The list after removing element:",age)
age.pop(2)                                    # remove element at index 2.
print("The list after removing element from index 2:",age)






