# Python program to find frequency of each character in a string


text = input("Enter a string: ")

# empty dictionary to store frequency
freq = {}

# count characters
for char in text:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

# display result
print("Character frequencies:")
for key, value in freq.items():
    print(f"{key} : {value}")
