# Python program to count words in a sentence


sentence = input("Enter a sentence: ")

# split into words
words = sentence.split()

# count words
print("Sentence:", sentence)
print("Number of words:", len(words))
