"default value of float() is 0.0"
a = 0.0
a = float()

"initiating value for float"
a = 11.5
a = float(11.5)


a = 10.5
print(round(a))  #11.0

b = 2.3657
print(round(b, 2))  #2.37


from math import floor, ceil, trunc

f = 2.3657
print(floor(f))  #2.0   
print(ceil(f))  #3.0
print(trunc(f))  #2.0

g = -2.3657
print(floor(g))  #-3.0
print(ceil(g))  #-2.0
print(trunc(g))  #-2.0
print(abs(g))  #2.3657. negative values will be converted to positive values
