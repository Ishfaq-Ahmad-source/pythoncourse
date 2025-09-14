"""Range: Range returns a sequence of numbers starting from 0 by default and increment by 1(by default)
 and stops before a specific number?"""
# seq = range(10)
for i in range(10): #if we use directly this line then we omit un and down these two line it works for both efficiently
# for i in seq:
    print(i)

for i in range(3,10): #range(start,end)
    print(i)

for i in range(3,10,2): #range(start,end,step)
    print(i)


