"""dictionary is a collection of key-value pairs. 
Each key is unique and maps to a value. 
Dictionaries are mutable, meaning you can change their content without changing their identity. 
They are defined using curly braces {} with key-value pairs separated by colons (:)."""

d = dict()
d = {}

d = {"a": 1, "b": 2, "c": 3}
print(d) #{'a': 1, 'b': 2, 'c': 3}

print(d["a"]) #1
print(d.get("b")) #2
print(d.get("d", "Key not found")) #Key not found 
print 

"""get methos does not raise an error if the key is not found, instead it returns the default value provided as the second argument 
if the key is not found in the dictionary. If no default value is provided, it returns None."""

d.update({"d": 4, "e": 5})
print(d) #{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}

d.setdefault("f", 6) # it will add the key-value pair to the dictionary if the key is not already present in the dictionary
print(d) #{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6}

print(d.setdefault("a")) #1. it will return the value of the key if the key is already present in the dictionary

d.setdefault("g")
print(d) #{'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': None}. it will add the key with value None to the dictionary if the key is not already present in the dictionary and no default value is provided


d.pop("a") # it will remove the key-value pair from the dictionary and return the value of the key
print(d) #{'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': None}  
"if we didnt pass the key to pop method it will raise a TypeError because pop method requires at least one argument which is the key to be removed from the dictionary" 
# d.pop() #error
print(d.pop("b")) #2. it will remove the key-value pair from the dictionary and return the value of the key
print(d) #{'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': None}

"""pop removes the key-value pair from the dictionary and returns the value of the key.
If the key is not found in the dictionary, it raises a KeyError."""

d.popitem() # it will remove and return an arbitrary key-value pair from the dictionary
print(d) #{'c': 3, 'd': 4, 'e': 5, 'f': 6}   
print(d.popitem()) #('g', None) 
print(d) #{'c': 3, 'd': 4, 'e': 5, 'f': 6}  


print(d.fromkeys(["h", "i"], 7)) # it will create a new dictionary with the keys from the iterable and the value as the second argument
print(d) #{'c': 3, 'd': 4, 'e': 5, 'f': 6}   


print(d.keys()) #dict_keys(['c', 'd', 'e', 'f']) list of keys in the dictionary
print(d.values()) #dict_values([3, 4, 5, 6]) list of values in the dictionary
print(d.items()) #dict_items([('c', 3), ('d', 4), ('e', 5), ('f', 6)]) list of key-value pairs in the dictionary    

