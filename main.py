# Write a Python program first to take a number as an input from the user,
# then check whether that number is even or odd and print the result.

a = int(input("Enter a number: "))
if a%2 == 0:
    print("This number is even.")
else:
    print("This number is odd.")