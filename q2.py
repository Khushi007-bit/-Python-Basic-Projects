# Create a function
def analyze_string(s):

    # Print the length of the string
    print("Length of string =", len(s))

    # Print the string in reverse
    print("Reverse string =", s[::-1])

    # Count vowels (case-insensitive)
    vowels = "aeiou"
    count = 0

    for ch in s.lower():
        if ch in vowels:
            count += 1

    print("Number of vowels =", count)

    # Print each character with positive and negative index
    for i in range(len(s)):
        print("Character =", s[i],
              "Positive index =", i,
              "Negative index =", i - len(s))


# Take input from the user
text = input("Enter a string: ")

# Handle empty string
if text == "":
    print("Empty string is not allowed.")
else:
    analyze_string(text)