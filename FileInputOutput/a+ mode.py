# a+ mode data are append and can be read.No any data loss.

f=open("C:/Users/lav01/Documents/apple.txt","a+")
f.write("Congratulations for learnt a+ mode.")
lav=f.read()
print(lav)    # no any data are printed becouse cursor reach at the end.
f.close()