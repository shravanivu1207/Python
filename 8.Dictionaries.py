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

#pop() --Removes the specified keys and returns the asscoiated value
da=ds.pop('b')
print(ds)
print(da)

#del()
del ds['c']
print(ds)

#clear()
ds.clear()
print(ds)

#Dic. Methods
qw={
    'www' :'world wide web',
    'pan' :'personal area network',
    'lan' :'local area network',
    'wan' :'wide area network'
}
print(qw.values())
print(qw.keys())
print(qw.items())
er=qw.items()
print(type(er))
print(len(er))
print(len(qw))

qa={'man':'Metropolitan Area Network'}
qw.update(qa)
print(qw)