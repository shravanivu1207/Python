#Asking Input from user
name = input("Enter Your Name - ")
print(f"Namaskara {name}")

#Printing An Output Using Concantination and Fromatted Strings
boyname = input("Enter Boy name - ")
girlname = input("Enter Girl name - ")
boyage = input("Enter Boy age - ")
girlage = input("Enter Girl age - ")
agediffer = abs((int(boyage)) - (int(girlage)))
print(type(agediffer))
print(f"{boyname} loves {girlname}. And age difference is {agediffer}")
print(boyname + " loves " + girlname + "." " And age difference is " +str(agediffer))

#Escape Sequence In Python
print("hello\nworld")
print("hello\tworld")
print("this is backlash - \\")
