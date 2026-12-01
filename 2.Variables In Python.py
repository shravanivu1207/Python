#Creating Variables In Python
a="shravani"
b="12"
print(a)
print(b)

#Data Types In Python
c=5
d="Python"
e=2.5
f=True
g=None
print(type(c))
print(type(d))
print(type(e))
print(type(f))
print(type(g))

#Type Conversion
print(int(12.9))
print(int("67"))
print(type(str(90)))
print(int(float("12.78")))
print(type(bool("True")))#????????????????????
print(type(bool("34"))) #?????????????????????

#Arithmetic Operators
a=10
b=3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(b**a)
print(a%b)
print(a//b)

#Assigning Values To A Multiple variables
a,b,c=10,20,30
print(a,b,c)

#Assigning Same Values To Multiple Variable In Same Line
a=b=c=100
print(a,b,c)

#Swaping 2 Variables
a=10
b=20
a,b=b,a
print(a)
print(b)