# Python program to print first and last characters of a string


text = input("Enter a string: ")

# check if string is not empty
if len(text) > 0:
    print("First character:", text[0])
    print("Last character:", text[-1])
else:
    print("String is empty!")
