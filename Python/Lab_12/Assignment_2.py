#Write a Python program to get a string made of the first 2 and last 2 characters   of a given string. If the string length is less than 2, return the empty string instead.

# Program to get a string made of the first 2 and last 2 characters

# Take input from the user
string = input("Enter a string: ")

# Check if the string length is less than 2
if len(string) < 2:
    result = ""
else:
    # Combine first 2 and last 2 characters
    result = string[:2] + string[-2:]

# Display the result
print("Resulting string:", result)
