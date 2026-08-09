def fibo(n1):
    if(n1==0 or n1==1):
        return n1
    return fibo(n1-1)+fibo(n1-2)
n=int(input("Enter number n:"))
for i in range(n):
    print(fibo(i),end=",")
