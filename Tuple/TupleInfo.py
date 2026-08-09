# immutable sequencess. use small bracket

tup=()
print(type(tup))
tup=(1,)                # One value always end with cammas otherwise it behave as int type .
print("Tuple",tup)
print(type(tup))
tup=(3,6,5,7,8,9,2)
print("Tuple value at index 3 is:",tup[3])
print("Some part of tuple print :",tup[2:6])  # (startIdx,endIdx) end index excluded.