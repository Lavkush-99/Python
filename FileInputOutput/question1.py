# create a file and add some data then replaceall occurences of java with python.

with open("C:/Users/lav01/Python Language/FileInputOutput/practice1data.py","w") as f:
    f.write("Hii everyone\n We are learning file I/O\n using Java.\n I like programing in Java.")

with open("C:/Users/lav01/Python Language/FileInputOutput/practice1data.py","r") as f:
    data=f.read()
newData=data.replace("Java","Python")
print(newData)
with open("C:/Users/lav01/Python Language/FileInputOutput/practice1data.py","w") as f:
    f.write(newData)