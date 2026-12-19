#Tuples
ds=(2,"python",7,0.5)
print(ds)
print(type(ds))

kj=("python",)
print(kj)

#accessing tuple elements
bv=("kei",5,9.5,"weq",3,0)
print(bv[2])
print(bv[1:5])

#Concatenation of Tuple
w=(0,7,9)
v=("hu","ha")
print(w+v) 

xc=(2,9,"hi")*3
print(xc)

#tuple methods
print(bv.count(5))
print(bv.index("weq"))

#sets
hj={3,"hello",80.9,1}
print(hj)
print(type(hj))

#creating a empty set
s=set()
print(s)
print(type(s))

w={3,9,0,2}
w.clear()
print(w)

v={3,0,9}
r={4,5,1,2}
print(v|r)
print(v&r)
print(v-r)
print(v^r)