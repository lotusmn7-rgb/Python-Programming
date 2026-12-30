try:
    # User input
    name = input("Enter your name: ").title()
    age = int(input("Enter your age: "))

    marks = []

    for i in range(3):
        mark = float(input("Enter marks: "))
        marks.append(mark)

    # List comprehension
    passed_marks = [m for m in marks if m >= 40]

    total = sum(marks)
    average = total / len(marks)

    # String methods
    print("\nStudent Name:", name.upper())

    print("Age:", age)
    print("Marks:", marks)
    print("Passed Subjects:", len(passed_marks))
    print("Average:", average)

    # File handling
    with open("student.txt", "w") as file:
        file.write("Name: " + name + "\n")
        file.write("Age: " + str(age) + "\n")
        file.write("Average: " + str(average))

    # Reading file
    with open("student.txt", "r") as file:
        print("\n--- Saved Student Details ---")
        print(file.read())

except ValueError:
    print("Please enter valid numbers.")