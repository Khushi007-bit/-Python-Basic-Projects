# Import required modules
import math
import random
from datetime import datetime

# Dictionary to store calculation history
history = {}

# Function for basic arithmetic
def basic_arithmetic():
    try:
        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = int(input("Enter Choice: "))

        if choice == 1:
            result = num1 + num2
            operation = "Addition"

        elif choice == 2:
            result = num1 - num2
            operation = "Subtraction"

        elif choice == 3:
            result = num1 * num2
            operation = "Multiplication"

        elif choice == 4:
            result = num1 / num2
            operation = "Division"

        else:
            print("Invalid Choice!")
            return

        print("Result =", result)

        # Store result with timestamp
        time = str(datetime.now())
        history[time] = f"{operation} = {result}"

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except ValueError:
        print("Error: Enter valid numeric values.")


# Function for scientific calculations
def scientific_calculation():
    try:
        num = float(input("Enter a Number: "))

        print("\n1. Square Root")
        print("2. Square")
        print("3. Factorial")

        choice = int(input("Enter Choice: "))

        if choice == 1:
            result = math.sqrt(num)

        elif choice == 2:
            result = math.pow(num, 2)

        elif choice == 3:
            result = math.factorial(int(num))

        else:
            print("Invalid Choice!")
            return

        print("Result =", result)

        # Store result with timestamp
        time = str(datetime.now())
        history[time] = f"Scientific Result = {result}"

    except ValueError:
        print("Error: Invalid Input.")

    except Exception as e:
        print("Error:", e)


# Function to generate random numbers
def random_numbers():
    try:
        count = int(input("How many random numbers? "))

        nums = []

        for i in range(count):
            nums.append(random.randint(1, 100))

        print("Random Numbers:", nums)

        # Store result with timestamp
        time = str(datetime.now())
        history[time] = f"Random Numbers = {nums}"

    except ValueError:
        print("Enter a valid number.")


# Function to view history
def view_history():
    if len(history) == 0:
        print("No history available.")
    else:
        print("\n===== Calculation History =====")
        for time, result in history.items():
            print(time, "->", result)


# Main Menu
while True:

    print("\n====== Smart Calculator & Data Manager ======")
    print("1. Basic Arithmetic")
    print("2. Scientific Calculation")
    print("3. Generate Random Numbers")
    print("4. View History")
    print("5. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            basic_arithmetic()

        elif choice == 2:
            scientific_calculation()

        elif choice == 3:
            random_numbers()

        elif choice == 4:
            view_history()

        elif choice == 5:
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Please enter a valid menu choice.")
        