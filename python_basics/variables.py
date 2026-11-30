a = "name"
b = a
print(a)
print(b)

print(id(a))   #4324349384
print(id(b)) # 4324349384
"both are pointing to the same object in memory"


s = "karthik"
t = "karthik"

print(id(s))  #4331018480
print(id(t))  #4331018480

"""both are pointing to the same object in memory because strings are immutable in python because both contains same data"""


f = "hi"
g = "hello"

print(id(f))  #4359094944 
print(id(g))  #4333771568

"""both are pointing to different objects in memory because both contains different data"""

a = 10 
b = 10 
print(id(a)) # 4394228160
print(id(b)) # 4394228160 

"""both are pointing to same memory location because integer is immutable"""

a = [1,2,3]
b = [1,2,3]
print(id(a)) # 4367600000
print(id(b)) # 4367601792

"""both are pointing to different memory location because list is mutable and both contains same data 
but they are different objects in memory"""

