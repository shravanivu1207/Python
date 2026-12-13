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

s=[3,9,8,7,4,0,1,2,6]
print(s[1:4])
print(s[::2])
print(s[::-2])
print(s[-1::-1])