#12.Write a Python program to swap two variables without a temporary variable.


a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

print("\nBefore swapping: a =", a, " b =", b)

# swap using tuple unpacking
a, b = b, a

print("After swapping:  a =", a, " b =", b)
