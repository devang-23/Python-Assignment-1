# Python program to check if a string ends with "World"


text = input("Enter a string: ")

# check using endswith()
if text.endswith("World"):
    print("The string ends with 'World'.")
else:
    print("The string does NOT end with 'World'.")
