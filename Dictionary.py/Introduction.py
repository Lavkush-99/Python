
# dictionary store key value pair with curly brackets.inside it we can place list and tuple.
# It have no order,mutable,can be create duoolicate value.
dic={
    "name":"Lavkush",
    "Branch":"AI&ML",
    "Topic":["dictionaty","Set"],
    "mark":(23,45,43,54)
}
print("The dictionary is: ",dic)
print(type(dic))

# we want to print some selective key value pair.

print("The mark in the dictionary is: ",dic["mark"])
dic["name"]= "Sanjay"
print("now dictionary:",dic)
diction={}                           #Empty dictionary
print(diction)
print(type(diction))