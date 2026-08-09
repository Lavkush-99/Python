with open("C:/Users/lav01/Documents/apple.txt","r") as f:
    data=f.read()
    print(data)             # data are printed no need of f.close().

with open("C:/Users/lav01/Documents/apple.txt","w") as f:
    f.write("new data starting from start.")