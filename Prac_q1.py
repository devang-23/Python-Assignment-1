#Write a python Script to check if a given string is a valid Identifier
text=input("Enter a String:")
if text.isidentifier():
    print(text+" is a valid identifier.")
else:
    print(text+" is not a valid identifier.")
