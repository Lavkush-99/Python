
# Continue use when we need to terminate from current iteration and continue with next iteration.

i=1
while i<19:
    if(i%3==0):
        print("It is multiple of 3",i)
        i+=1                                # update value otherwise loop run infinite times.
        continue
    else:
        print("It is not valid answer.")
    i+=1