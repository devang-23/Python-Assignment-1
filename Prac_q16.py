# Python program to find length of string without using len()


text = input("Enter a string: ")

count = 0
for char in text:
    count += 1   # increase counter for each character

print("Length of the string:", count)
