# Employee Class
class Employee:

    # Constructor to initialize employee details
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name

        # Store department and salary in a tuple
        self.details = (department, salary)

    # Method to display employee details
    def show_details(self):
        print("Employee ID :", self.emp_id)
        print("Name        :", self.name)
        print("Department  :", self.details[0])
        print("Salary      :", self.details[1])
        print("--------------------------")


# Empty dictionary to store Employee objects
employees = {}

# Add 3 employees
for i in range(3):
    print(f"\nEnter details of Employee {i+1}")

    emp_id = input("Enter Employee ID: ")
    name = input("Enter Name: ")
    department = input("Enter Department: ")
    salary = float(input("Enter Salary: "))

    # Create Employee object
    emp = Employee(emp_id, name, department, salary)

    # Store object in dictionary
    employees[emp_id] = emp

# Display all employee details
print("\n===== Employee Details =====")
for emp in employees.values():
    emp.show_details()