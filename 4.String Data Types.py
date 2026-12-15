#Common String Operations
#1.Concatenation
a='app'
b='le'
print(a+b)
print("man" + "go")
c="app" + " " + "le"
print(c)

#Repetition
s="100 "*3
print(s)
print("namaskara "*4)

#String Methods
#1.upper()
print("Namaskara".upper()) #takes no arguments

#2.lower()
print("NAMASKARA".lower()) #takes no arguments

#3.strip()
print("        P Ython   ".strip())
print("   \"       P Ython   \"   ".strip())
w="banana"
print(w.strip("ba"))
print(w.strip("ab")) #takes only one argument   
'''
here we know need to put comma btw the argument "ba",still it considers 
as indiviual character
'''
print("apple".strip("a"))

#4.replace(old,new)
print("Welcome To Java".replace("Java","Python"))
print("banana".replace("a","o",2))

#Accessing String Characters
#1.Indexing
abc="Python"
print(abc[2])
print(abc[-2])

#2.Slicing
err="Hello"
print(err[:3])
print(err[::1])
print(err[::-1])
print(err[::2])
xyz="Welcome To PytHON"
print(xyz[:9])
wqe="mangoes"
print(wqe[1:4:2])
print(wqe[-4:-7:-2])
print(wqe[3:1:-2])
print(wqe[3:0:-2])
print(wqe[-7:-4:2])

#Length of String
print(len("welcome To java"))

az='''chandan said "hello"   
darshan said 'hi' '''
print(az)  #For multi-line string - triple coats for compulosary
az='''
chandan said 'hello'
    darshan said 'hi'  
    '''
print(az)

iu="python"
print(iu.replace("","-"))
nv="  ja  va  "
print(nv.replace(" ","-"))
lk="hello world"
print(len(lk.replace(" ","")))
