## integer 

t = 4
print(t)
print(type(t))

i = 98
print(i)
print(type(i))

# float 
a = 33.4
print(a,type(a))
b = 44.22
print(b, type(b))
e = 44.33e2
print(e,type(e))
w = 44.22
print(w,type(w))


# complex
i = 2+9j
o = 3+2j
print(i+o)
print(i,type(i))
print(type(2))
print(type(9j))
print(i.real,  i.imag)

#### append 

l = ['a', 'b', 'c', 'd']
l.append(34)
l.append(34.3)
l.append(4+3j)
l.append(True)
l.append([0,1,2])
l.append((3,4,5))
l.append({5,6,7})
l.append({9:'a', 10:'b', 11:'c'})
l.append('nikhil')
l.append(range(12,15))
print(l)

## extend

l = ['a', 'b', 'c', 'd']
l.extend(34)
l.extend(34.3)
l.extend(4+3j)
l.extend(True)
l.extend([0,1,2])
l.extend((3,4,5))
l.extend({5,6,7})
l.extend({9:'a', 10:'b', 11:'c'})
l.extend('nikhil')
l.extend(range(12,15))
print(l)


## insert 
positive index 
l = ['a', 'b', 'c', 'd']
l.insert(2,'hi')
print(l)

negitive index
l = ['a', 'b', 'c', 'd']
l.insert(-2,'hi')
print(l)

# pop

l = [1,2,3,4,5]
a = l.pop()
print(a,l)
b = l.pop(2)
print(b,l)
c = l.pop(2)
del l[0]
print(l)


#remove
l = [1,2,3,4]
a = l.remove(3)
print(a,1)
print(l.remove(5))


##clear 
l = [1,2,3,4,5]
l.clear()
print(l)

#reverse 
l = [1,2,3,4,5]
print  (id(1))
a = l.remove()
print(a,1)
print(id(1))

## sort 
l = [1,4,2,6,5,3]
print (id(1))
a = l.sort()
print(a,l)
print(id (l))
l = [50, 10, 40, 20, 30]
print(l.sort (reverse = True))
print (l)

## index 
l = [1,2,1,4,6,1,7]
print(l.index(1))
print(l.index(1,3))
print(l.index(1,3,5))
print(l.index(9))