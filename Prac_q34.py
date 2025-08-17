# Python program to print ASCII value of each character in a string


text = input("Enter a string: ")

print("Character : ASCII Value")
for ch in text:
    print(ch, ":", ord(ch))
