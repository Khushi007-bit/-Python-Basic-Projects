# Student Class
class Student:

    # Constructor to initialize student details
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks_list = []   # Empty list to store marks

    # Method to add marks
    def add_mark(self, mark):
        try:
            mark = float(mark)

            # Check if marks are valid
            if mark < 0 or mark > 100:
                raise ValueError("Marks should be between 0 and 100.")

            self.marks_list.append(mark)

        except ValueError as e:
            print("Invalid Input:", e)

    # Method to calculate average
    def get_average(self):
        if len(self.marks_list) == 0:
            return 0
        return sum(self.marks_list) / len(self.marks_list)

    # Method to display student details
    def display_info(self):
        print("\n----- Student Details -----")
        print("Name :", self.name)
        print("Roll No :", self.roll_no)
        print("Marks :", self.marks_list)
        print("Average :", self.get_average())


# Main Program
name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

# Create Student object
student = Student(name, roll_no)

# Take 5 marks from user
for i in range(5):
    mark = input(f"Enter mark {i+1}: ")
    student.add_mark(mark)

# Display student information
student.display_info()