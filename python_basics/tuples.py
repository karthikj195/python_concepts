"create a tuple"
t = (1, 2, 3)
print(t) #(1, 2, 3)

t = tuple()
print(t) #()

t = (1,)
print(t) #(1,)

t = (1, 2, 3)
print(t[0]) #1
print(t[1]) #2
print(t[2]) #3

print(t[-1]) #3
print(t[-2]) #2
print(t[-3]) #1

"""tuples are immutable"""
# t[0] = 10 # TypeError: 'tuple' object does not support item assignment

"""count method returns the number of occurrences of the element in the tuple"""
t = (1, 2, 3, 1, 2, 3)
print(t.count(1)) #2

"""index method returns the index of the first occurrence of the element in the tuple"""
t = (1, 2, 3, 1, 2, 3)
print(t.index(1)) #0
print(t.index(2)) #1


