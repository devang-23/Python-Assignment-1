#11.Write a Python program to check if a keyword exists in Python.
import keyword
word=input("Enter a word:")
if keyword.iskeyword(word):
    print("keyword")
else:
    print("not Keyword")
    
