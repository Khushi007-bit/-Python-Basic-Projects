# Import math module
import math

try:
    # Take a sentence as input
    sentence = input("Enter a sentence: ")

    # Split the sentence into words
    words = sentence.split()

    # Store unique words in a set
    unique_words = set(words)

    # Print unique words in sorted order
    print("\nUnique Words (Sorted):")
    for word in sorted(unique_words):
        print(word)

    # Count unique words
    count = len(unique_words)

    # Print square of the count using math module
    print("\nTotal Unique Words:", count)
    print("Square of Total Unique Words:", math.pow(count, 2))

# Handle unexpected errors
except Exception as e:
    print("Error:", e)