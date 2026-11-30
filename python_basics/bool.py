"default value of bool() is False"
a = False
a = bool()

a = True
a = bool(1)


a = 10 
print(bool(a))  #True

a = 0 
print(bool(a))  #False

a = -3
print(bool(a))  #True. negative values will be converted to True


A = "Hello"
print(bool(A))  #True. non-empty strings will be converted to True

A = ""
print(bool(A))  #False. empty strings will be converted to False

A = " "
print(bool(A))  #True. non-empty strings will be converted to True 


s = "ahello"
print(isinstance(s, str))  #True. s is an instance of str class 

