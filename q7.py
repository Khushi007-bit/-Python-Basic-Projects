# Lambda function to calculate square
square = lambda x: x * x

try:
    # Generate numbers from 1 to 20
    numbers = range(1, 21)

    # Store squares in a list using lambda function
    squares = [square(num) for num in numbers]

    # Print all squares
    print("Squares of numbers from 1 to 20:")
    print(squares)

    # Print only even squares
    print("\nEven Squares:")
    for num in squares:
        if num % 2 == 0:
            print(num, end=" ")

# Handle unexpected errors
except Exception as e:
    print("Error:", e)