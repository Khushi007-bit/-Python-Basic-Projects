# Function to manage student database
def student_database():

    # Empty dictionary to store student records
    # Roll number is the key
    students = {}

    while True:
        # Display menu
        print("\n===== Student Database Menu =====")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            # Add Student
            if choice == 1:
                roll = input("Enter Roll Number: ")
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                city = input("Enter City: ")

                # Store record using update()
                students.update({
                    roll: {
                        "Name": name,
                        "Age": age,
                        "City": city
                    }
                })

                print("Student added successfully!")

            # Search Student
            elif choice == 2:
                roll = input("Enter Roll Number to Search: ")

                # Use get() method
                student = students.get(roll)

                if student:
                    print("\nStudent Found:")
                    print("Name :", student["Name"])
                    print("Age  :", student["Age"])
                    print("City :", student["City"])
                else:
                    print("Student not found!")

            # Display All Students
            elif choice == 3:
                if len(students) == 0:
                    print("No student records available.")
                else:
                    print("\n----- Student Records -----")
                    for roll, details in students.items():
                        print("Roll No :", roll)
                        print("Name    :", details["Name"])
                        print("Age     :", details["Age"])
                        print("City    :", details["City"])
                        print("-------------------------")

            # Exit
            elif choice == 4:
                print("Exiting Student Database...")
                break

            else:
                print("Invalid choice! Please enter 1 to 4.")

        # Handle invalid input
        except ValueError:
            print("Error: Please enter valid numeric input for choice and age.")


# Call the function
student_database()