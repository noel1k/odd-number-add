print("i cant add even numbers please only use odd ones :)")
user = int(input("give me a number: "))
user1 = int(input("give me another number: "))
user2 = int(input("give me another number: "))
user3 = int(input("give me another number: "))
user4 = int(input("give me another number: "))


if (user % 2 != 0):
    print ("i can use this number")
else:
    print("i cant use this")
    
if (user1 % 2 != 0):
    print ("i can use this number")
else:
    print("i cant use this")
    
if (user2 % 2 != 0):
    print ("i can use this number")
else:
    print("i cant use this")
    
if (user3 % 2 != 0):
    print ("i can use this number")
else:
    print("i cant use this")
    
if (user4 % 2 != 0):
    print ("i can use this number")
else:
    print("i cant use this")

total = user + user1 + user2 + user3 + user4
print (total)
