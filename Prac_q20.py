# Python program to check if a string is a palindrome

text = input("Enter a string: ")

# reverse the string using slicing
reversed_text = text[::-1]

# check if palindrome
if text == reversed_text:
    print(f"'{text}' is a palindrome.")
else:
    print(f"'{text}' is NOT a palindrome.")
