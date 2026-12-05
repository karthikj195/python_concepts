"""sets are unordered collection of data types that is iterable, mutable and has no duplicate elements. 
Python’s set class represents the mathematical notion of a set. 
The major advantage of using a set, as opposed to a list, is that it has a highly optimized method for checking whether a specific element is contained in the set."""

from os import name


s = {1, 2, 3, 4, 5}
print(s) #{1, 2, 3, 4, 5}

s = set()
print(s) #set() 

s = ()
print(s) #()


s = {1, 2, 3, 4, 5, 1, 2, 3}
print(s) #{1, 2, 3, 4, 5} 

s = {1, 2, 3, 4, 5}
a = {4, 5, 6, 7, 8}
print(s.union(a)) #{1, 2, 3, 4, 5, 6, 7, 8} union of two sets
print(s.intersection(a)) #{4, 5} intersection of two sets
print(s.difference(a)) #{1, 2, 3} difference of two sets
print(a.difference(s)) #{6, 7, 8} difference of two sets
print(s.symmetric_difference(a)) #{1, 2, 3, 6, 7, 8} symmetric difference of two sets   


print(s.update(a)) # None
s.update(a) # it will add the elements of set a to set s
print(s) #{1, 2, 3, 4, 5, 6, 7, 8}

x = {1, 2, 3, 4, 5}
c = {3,4,5,6,7}
x.intersection_update(c) # it will update the set x with the intersection of set x and set c
print(x) #{3, 4, 5}

"""difference between intersection and intersection_update is that 
intersection returns a new set with the intersection of two sets 
whereas intersection_update updates the set with the intersection of two sets"""

print(x.intersection(c)) #{3, 4, 5} intersection of two sets
print(x) #{1, 2, 3, 4, 5} example of intersection method which returns a new set with the intersection of two sets and does not update the set x


s = {1, 2, 3}
s.add(4) # it will add the element 4 to the set s
print(s) #{1, 2, 3, 4}  

s.add("hello")
print(s) #{1, 2, 3, 4, 'hello'}

s.update("hello")
print(s) #{1, 2, 3, 4, 'hello', 'e', 'l', 'o', 'h'} it will add each character of the string as a separate element in the set because string is an iterable and it will convert the string to a set of characters


s.update(["hi"])
print(s) #{1, 2, 3, 4, 'hello', 'e', 'l', 'o', 'h', 'hi'} it will add each element of the list as a separate element in the set because list is an iterable and it will convert the list to a set of elements

s.update({"name": "karthik"})
print(s) #{1, 2, 3, 4, 'hello', 'e', 'l', 'o', 'h', 'hi', 'name'} it will add each key of the dictionary as a separate element in the set because dictionary is an iterable and it will convert the dictionary to a set of keys 

s.remove(1) # it will remove the element 1 from the set s
print(s) #{2, 3, 4, 'hello', 'e', 'l', 'o', 'h', 'hi', 'name'}  

s.discard(2) # it will remove the element 2 from the set s
print(s) #{3, 4, 'hello', 'e', 'l', 'o', 'h', 'hi', 'name'}

"""both remove and discard methods are used to remove an element from a set but the difference between them is that
remove method raises a KeyError if the element is not present in the set whereas discard method does not raise any error if the element is not present in the set"""

# s.remove(10)
# print(s) #KeyError: 10

s.discard(10)
print(s) #{3, 4, 'hello', 'e', 'l', 'o', 'h', 'hi', 'name'} no error is raised because the element 10 is not present in the set s

s.pop() # it will remove and return an arbitrary element from the set s
print(s) #{4, 'hello', 'e', 'l', 'o', 'h', 'hi', 'name'}

s.pop()
print(s) #{'hello', 'e', 'l', 'o', 'h', 'hi', 'name'}