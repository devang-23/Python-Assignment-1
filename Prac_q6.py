#6.Why does 1.1 + 2.2 not exactly equal 3.3 in Python?
'''Python stores floating-point numbers using the IEEE 754 standard (binary floating-point representation).

Numbers like 1.1 and 2.2 cannot be represented exactly in binary.

Instead, Python stores them as approximations.

When you add 1.1 + 2.2, the internal binary approximations don’t add up to exactly 3.3, but something like:

3.3000000000000003 that's why'''
print(1.1+2.2) #false
#how to fix
#Use round()
print(round(1.1+2.2,2)) #true
