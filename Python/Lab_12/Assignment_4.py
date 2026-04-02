#Write a Python program to sort a string lexicographically.

# Program to sort a string lexicographically

# Take input from the user
string = input("Enter a string: ")

# Convert the string into a sorted list of characters
sorted_string = ''.join(sorted(string))

# Display the result
print("Lexicographically sorted string:", sorted_string)
