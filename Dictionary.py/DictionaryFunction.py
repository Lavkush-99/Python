student={
    "name":"Lavkush Yadav",
    "Branch":"AI&ML",
    "Subject":{
        "phy":23,
        "chem":24,
        "maths":25
    }
}
print("The student detail: ",student)
print("The all key in the dictionary is: ")
print(student.keys())                           # All key are printed
print(type(student.keys()))
print(list(student.keys()))
print(type(student.keys()))
print(len(student.keys()))

print("All the value of the dictionary is : ",student.values())                   # All value in the dictionary are printed.
print("The type of the value in the dictionary is: ",type(student.values()))
print("Value type convert into list: ",list(student.values()))

                                                                      
print("The key,value pair of the dictionary is :",student.items())    # it is return key value pair.
print("The key,value pairs in list formet is: ",list(student.items())) 
pairs=list(student.items())           
print("The element of the list at index 1 is: ",pairs[1])

# We can get value of any key by two method 1. dic.get("key") - it is always run whatever key present or not.
# 2. dic["key"] - it is also give value of spacifie key but when key are not present it give error so we use 1st .

print("The value of key name is : ",student["name"])
print("The value of key namr is: ",student.get("name"))
print("Not present key in dictionary:",student.get("name1"))

newdic={"name":"Sanjay","Year":2}
student.update(newdic)                           # when we need to add some key,value pair in dictionary so use dic.update(newdic).
print("The updated dictionary is: ",student)

remVal=student.pop("Branch")                 # remove any key-value pair
print("After removing the dictionary:",student)

copied=student.copy()                   # copy of student dictionary are ready.
print("The copy of student dictionary are:",copied)