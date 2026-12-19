a = 'PYTHON is simple, PYTHON is easy to LEARN'
b= a.lower()
c= a.upper()
d= a.swapcase()
e= a.title()
f= a.capitalize()
print('original:',a)
print('lower:',b)
print('upper:',c)
print('swapcase:',d)
print('title:',e)
print('capitalize:',f)

# count, stratswith, endswith 

s = 'python is python'
print(s.count('th'))
print(s.startswith('py'))
print(s.endswith('on'))

# find ,index
s = "abcdefghijklmnopqrstuvwxyz"
print(s.find('d'))
print(s.find('d', 5))
print(s.find('d', 5,7))
print(s.index('d'))
print(s.index('d',5))
print(s.index('d', 5,7))
print()
print()

#### rfind, rindex
s = "abcdefghi"
print(s.rfind('d'))
print(s.rfind('d', 5))
print(s.rfind('d', 5,7))
print(s.rindex('d'))
print(s.rindex('d',5))
print(s.rindex('d', 5,7))
print()
print()




