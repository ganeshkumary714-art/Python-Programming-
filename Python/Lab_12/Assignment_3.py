#Write a Python program to count the occurrences of each word in a given sentence.

# Program to count the occurrences of each word in a given sentence

# Take input from the user
sentence = input("Enter a sentence: ")

# Convert to lowercase to count words case-insensitively
sentence = sentence.lower()

# Split the sentence into words
words = sentence.split()

# Create an empty dictionary to store word counts
word_count = {}

# Count each word
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Display the word counts
print("\nWord occurrences:")
for word, count in word_count.items():
    print(word, ":", count)
