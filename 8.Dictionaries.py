#Creating a Dictionaries
ds={
    "a" : "Apple",
    'b' : "Ball"
}
print(ds)

#Accessing Dictionaries
print(ds['a'])

#Accessing Dictionaries Using get() func. -- It doesn't throw a error if key is not found
print(ds.get('b'))
print(ds.get('c'))
print(ds.get('c'),"Not Found")

#Adding and Updating the elements
ds['c']='Cat'
print(ds)
ds['a']='Apples'
print(ds)