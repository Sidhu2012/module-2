print(" 1 bike ")
print("2 car")
choice = (int(input("enter 1 or 2")))

if choice == 1:
    print(" 1 scooty")
    print("2 mountain bike")
    
    chosse= (int(input("enter 1 or 2")))  
    if chosse == 1:
        print("you picked scooty")
    else:
        print("you picked monutain bike")

elif choice == 2 :
    print("1 bmw")
    print("2 tesla")
    chosse= (int(input("enter 1 or 2")))
    if chosse == 1:
        print("you picked bmw")
    else:
        print("you picked tesla")
else :
    print("invalid option 1 or2")