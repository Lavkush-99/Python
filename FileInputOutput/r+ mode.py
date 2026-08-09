# overwrite from starting and read the data.No data loss.

f=open("C:/Users/lav01/Documents/apple.txt","r+")
f.write('Sanjay Yadav')
print(f.read())             # sanjay yadav are append at starting cursor move 12 letter so from starting 12 letter are escaped.
f.close()