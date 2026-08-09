# every file pre open then can be read and write
# f=("filename","mode")  - mode means read/write/append
f= open("C:/Users/lav01/Documents/apple.txt","w")
data=f.read()                                    # if we read data then we cannot print data line by line.
print(data)
line1=f.readline() 
print(line1)
f.close()

f= open("C:/Users/lav01/Documents/apple.txt","r")
data=f.read(10)
print(data)
line1=f.readline()          # when we need to print line by line.
print(line1)
line2=f.readline()
print(line2)
f.close()

