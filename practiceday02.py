
a = "python"
print(a[5])

a = "python"
print(a[:3])

a = "python"
print(a[:6])

a = "python"
print(a[2:6])


a = "python"
print(a[2:6:2])

a = "python"
print(a[:-4])


numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:5:2])



                
text = "I love Python"

result = text.split("love")

print(result)

a = " nikhil is a very smart boy "
output = a.split("very")
print(output)


names = "nikhil, lucky, subbu, gagan, suman, sai "
get= names.split("suman")
print(get)

s = ("a, b, c, a, h, a, e, a")
u=s.split("a")
print(u)

s = ("-,-,-,-")
u=s.split("-")
print(u)

words = ["I", "love", "Python"]

result = " ".join(words)

print(result)

words = ["I", "love", "Python"]

result = ",".join(words)

print(result)

words = ["I", "love", "Python"]

result = "-".join(words)

print(result)

words = ["I", "love", "Python"]

result = "       ".join(words)

print(result)


j = ["nikhil", "lucky", "subbu", "gagan", "suman", "sai"]
h = " bunny ".join(j)
print(h)

# identity tokens & statements

a=44
b=22
c=33
print(a+b+c)

# keywords
import keyword
print(keyword.kwlist)
print(len(keyword.kwlist))

# identifies

num1= 10
n2m = 20
a = 30 
A = 20
print(a)
print(A)

# variables
name = 'nikhil'
age = 23
print(name)
print(age)

# assignment
a = 40
b = 50
print(a,b)

# multiple assigment 
a,b,c = 10,20,30
print(a,b,c)
a = b = c = 10
print(a,b,c)

# reassignment
x=10
x=20
x=30
print(x)

#deleting variable
a = [1,2,3]
b = a
del a 
print(b)



