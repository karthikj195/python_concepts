s = "hello"
print(max(s))  #o. max() will return the maximum value in the string based on ASCII values

s = "hello"
print(min(s))  #e. min() will return the minimum value in the string based on ASCII values

l =["hi", "hello", "how", "are", "you"]
print(max(l))  #you. max() will return the maximum value in the list based` on ASCII values`
print(min(l))  #are. min() will return the minimum value in the list based` on ASCII values`            

print(max(l, key=len))  #hello. max() will return the maximum value in the list based on length of the elements
print(min(l, key=len))  #hi. min() will return the minimum value in the list based on length of the elements

"Ascii value for A is 65 and for a is 97. so A < a. so max() will return a and min() will return A"


