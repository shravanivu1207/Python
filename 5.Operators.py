#Assignment Operators
a=10
b=5
a+=b # a=15
a-=b # a=10
a*=b # a=50
a/=b # a=10
a%=b # a=0
print(a)

#Comparison Operators
a=10
b=20
print(a==b)
print(a<b)
print(a>b)
print(a<=b)
print(a>=b)
print(a!=b)

#Logical Operators
a=10
b=5
c=20
print((a>b) or (b>a) and (c>a))
print(not(a>b))

#Membership Operators
a="python" #also similar in lists and tuples
print("p" in a)
v="648832"
print("2" in v)
m="43.90"
print("." in m)

#Bitwise Operator
ds=4
dc=5
print(ds&dc)
print(ds|dc)
print(ds^dc)
print(~dc) #~(a) = -(a+1)
print(dc<<1) #when we do left shift value increases 
print(dc>>1) #when we do right shift value decreases

