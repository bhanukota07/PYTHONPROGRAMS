t = (10,20,20)
#t[0] = 99
a,b = (1,2)
print(a+b)
print({1, 2} | {2, 3})
print({1, 2} & {2, 3})

#*args
def total(*a):
    return sum(a)
print(total(3,5,7))


import math
print(math.sqrt(28))