#15.Write a menu Python program for a given string:
def menu():
    print("\n---- String Operation Menu----")
    print(" 1.Display Lenght of String")
    print(" 2.Convert to Uppercase")
    print(" 3.convert to lOwercase")
    print(" 4.Exit")
text=input("Enter a String:")
while True:
    menu()
    choice=int(input("enter your choice[1-4]:"))
    if choice==1:
        print("Length of String:", len(text))
    elif choice==2:
        print("Uppercase:",text.upper())
    elif choice==3:
        print("Lower:",text.lower())
    elif choice==4:
        print("exiting---")
        break
    else:
        print("enter a valid choice")
        
