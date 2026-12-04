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
print("NAMASKARA".lower()) #takes no arguments
print("        P Ython   ".strip())
print("   \"       P Ython   \"   ".strip())
w="banana"
print(w.strip("a,b")) #takes only one argument
print("apple".strip("a"))