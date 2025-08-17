"""14.	Write a Python program to check whether an identifier is valid.
1.	Write a Python program to display the type of a variable."""
identifier = input("Enter a string: ")

# check using isidentifier()
if identifier.isidentifier():
    print(f"'{identifier}' is a valid Python identifier.")
else:
    print(f"'{identifier}' is NOT a valid Python identifier.")
# Chek type of the variable
a=10
print("type of variable a:",type(a))
