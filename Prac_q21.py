# Python program to check if a given word exists in a string

text = input("Enter a string: ")
word = input("Enter a word to search: ")

# check using 'in' operator
if word in text:
    print(f"The word '{word}' exists in the string.")
else:
    print(f"The word '{word}' does NOT exist in the string.")
