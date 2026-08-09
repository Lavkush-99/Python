
# escape sequence charactor(\n) uses. Use to print word in next line.

str= "Lavkkush\nYadav\nBranch-AI&ML"
print(str)

  # concatenation

str1="Sanjay"
str2="\tYadav"      # \t - give space of one tab
str=str1+str2
print(str)

  # Length of String- Space,charactor also included.

print("The length of the string str is:",len(str1))

# Can be print any position's charactor.
# String character can not be change by assigning value.

string= "Lavkush Yadav"
ch1=string[0]
print(ch1)
ch2=string[1]
ch3=string[2]
print(ch3)
ch=string[7]
print(ch)

  # Slicing-Some part of the string get where ending index are exclude.

str3="Lavkush Yadav"
print(str3[0:6])
print(str3[3:])   # string print upto last and last charactor are included.
print(str3[:9])

# Indexing can be in negative value start from last charecter with -1.

print(str3[-7:-1])

# Sting function
# 1. str.endwith() - Our string end with as pass value in parathensis if match then return true else false.

str4=input("Enter string: ")
print(str4.endswith("dav"))

# str.capitalize - It change the string in capitalize form(only 1st character) not in original if i want to change in original string 
#  then applied property varaible stored inthe same variable.

string1=input("Enter string1:")
print(string1.capitalize())   # function calling- not permament change in original string.
string1=string1.capitalize()       # result store
print(string1)                 # Original string are changed.


# str.replace(old,new) - when we want to replace any character from other character.

str5=input("Enter str5:")
str6=str5.replace("lav","san")
print(str6)

# str.find("word") - this is tell about index of first occurence in str string.

str7="Lavkushkhushboo"
str8=str7.find("u")
print("The index of 1st occurece u at:",str8)

# str.count("am") - how many times am occur in string str.

str9="lavkushYadavKhushbooSanjayJyotiYadav"
print("The number of occurence u in string str9:",str9.count("u"))