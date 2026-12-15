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
print(type(bool("34")))
print(type(bool("")))
print(bool("56"))
print(bool(""))
print(bool(0))
print(bool())
print(bool("empty")) #True
print(bool(False)) #False
print(type(str(True)))
print(type(float(True)))
print(type(float("32.89")))

x=89
if x==34:
    print("Take Path 1")
else :
    print("Take Path 2")
    """There is only one bool() rule in Python.
      Whether Python runs it behind an 'if' or you call bool() directly in type conversion, 
      it uses the exact same function (empty/0/"" = False, anything else = True)."""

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

####
print(float(True))
print(float(False))
print(str(True))
print(type(str(True)))
print(type(True))