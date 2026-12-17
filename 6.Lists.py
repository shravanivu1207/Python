#creating a list
qw=[2,"apple",12.98,True,[2,[6,7]]]
print(qw)

#Accessing List Elements
print(qw[0])
print(qw[-1][1][1])

#Changing a specific elements in Lists
qw[0] = 3
print(qw)

#append()- Add elements to the end of the list
qw.append(3)
print(qw)

#insert()- insert a element to specifc index
qw.insert(3,"grapes")
print(qw)

#remove()
er=[2,9,4,2]
er.remove(2)
print(er)

#pop()
er.pop()
print(er)
er.pop(1)
print(er)
er.clear()
print(er)

s=[3,9,8,7,4,0,0.9,1,2,6]
print(s[1:4])
print(s[::2])
print(s[::-2])
print(s[-1::-1])

#Lists common functions and methods
#1.len()
print(len(s))

#sorted()-- returns a new sorted list without changing the orginial lists
r=['b','c','a']
print(sorted(r))

#sum()--returns the sum of elements in lists(only for numerical list)
print(sum(s))

#index(element)-- returns a index of the first occurence of specified element
vb=["a",5,5,12.09]
print(vb.index(5))

#count(element)--returns the number of occurrences of a element in the lists
print(vb.count(5))

#reverse()--it reverse the elements of the list
vb.reverse()
print(vb)

#sort()--sorts the elements of the list(ascending order by default)
va=[3,1,0,5,2]
va.sort()
print(va)

#nested lists
ty=[
    [1,3,"a",5],
    [6,4,0]
]
print(ty)
print(ty[1][1])

