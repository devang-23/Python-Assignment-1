import string


text = input("Enter a string: ")

# remove punctuation
no_punct = "".join(ch for ch in text if ch not in string.punctuation)

print("Original string:", text)
print("String without punctuation:", no_punct)
