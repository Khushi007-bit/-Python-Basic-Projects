# Function to manage student marks
def manage_marks():
    marks = []   # Empty list to store marks

    try:
        # Take 5 subject marks as input
        for i in range(5):
            mark = float(input(f"Enter marks for Subject {i + 1}: "))
            marks.append(mark)

        # Calculate average
        average = sum(marks) / len(marks)

        # Print highest and lowest marks
        print("\nAverage Marks =", average)
        print("Highest Marks =", max(marks))
        print("Lowest Marks =", min(marks))

        # Sort marks in descending order
        marks.sort(reverse=True)

        # Print sorted marks
        print("Marks in Descending Order =", marks)

    # Handle invalid (non-numeric) input
    except ValueError:
        print("Error: Please enter only numeric values.")

# Call the function
manage_marks()