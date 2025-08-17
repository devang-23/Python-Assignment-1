# Python program to check if a string starts with "Hello"


text = input("Enter a string: ")

# check using startswith()
if text.startswith("Hello"):
    print("The string starts with 'Hello'.")
else:
    print("The string does NOT start with 'Hello'.")
