# Python program to extract the middle three characters from a string

text = input("Enter a string: ")

# check if length is at least 3
if len(text) < 3:
    print("String too short!")
else:
    mid = len(text) // 2   # middle index
    middle_three = text[mid-1 : mid+2]   # slice 3 characters
    print("Original string:", text)
    print("Middle three characters:", middle_three)
