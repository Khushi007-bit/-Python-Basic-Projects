# Import required modules
import random
import math

try:
    # Create an empty set
    numbers = set()

    # Take 10 numbers as input
    for i in range(10):
        num = int(input(f"Enter number {i+1}: "))
        numbers.add(num)   # Stores only unique numbers

    # Convert set to tuple
    num_tuple = tuple(numbers)

    print("\nUnique Numbers (Set):", numbers)
    print("Tuple:", num_tuple)

    # Pick 3 random numbers from the tuple
    if len(num_tuple) >= 3:
        random_numbers = random.sample(num_tuple, 3)
        print("3 Random Numbers:", random_numbers)
    else:
        print("Not enough unique numbers to pick 3 random numbers.")

    # Calculate sum and square root
    total = sum(num_tuple)
    print("Sum of Tuple Elements:", total)

    if total >= 0:
        print("Square Root of Sum:", math.sqrt(total))
    else:
        print("Square root cannot be calculated for a negative sum.")

# Handle invalid input
except ValueError:
    print("Error: Please enter only numeric values.")

# Handle any other unexpected errors
except Exception as e:
    print("Error:", e)