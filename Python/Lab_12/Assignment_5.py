#Write a Python program to count occurrences of a substring in a string.

# Program to count occurrences of a substring in a string

# Take input from the user
string = input("Enter the main string: ")
substring = input("Enter the substring to count: ")

# Count occurrences using count() method
count = string.count(substring)

# Display the result
print(f"The substring '{substring}' occurs {count} times in the string.")

