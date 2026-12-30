# List
students = ["Ram", "Sita", "Hari"]
students.append("Gita")
students.remove("Hari")

# Tuple
course = ("Python", "Computer Engineering")

# Dictionary
student = {
    "name": "Ram",
    "age": 20,
    "marks": 85
}

student["marks"] = 90
student["faculty"] = "Computer"

# Set
subjects = {"Python", "Java", "Python", "C"}

print("--- Student Records ---")
print("Students:", students)
print("First Student:", students[0])

print("Course:", course)
print("Student Details:", student)
print("Student Name:", student["name"])

print("Unique Subjects:", subjects)
print("Total Students:", len(students))