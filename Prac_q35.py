#find the most frequent character in a string
text=input("Enter a String:")
#find the maximum frequency
max_freq=max(text.count(ch) for ch in text)

#with same Frequency Collect
most_com_char=[]

for ch in set(text):
    if text.count(ch)==max_freq:
        most_com_char.append(ch)
print("most frequent Character(s):", most_com_char)
print("Frequency:",max_freq)
