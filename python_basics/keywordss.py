from keyword import kwlist

for keyword in kwlist:
    print(keyword)

"""else
except
finally
for
from
global
if
import
in
is
lambda
nonlocal
not
or
pass
raise
return
try
while
with
yield"""


from keyword import iskeyword
print(iskeyword("if"))  # True
print(iskeyword("hello"))  # False  

