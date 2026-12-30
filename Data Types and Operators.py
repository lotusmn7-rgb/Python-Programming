name = input("Enter student name: ")

sub1 = float(input("Enter marks in subject 1: "))
sub2 = float(input("Enter marks in subject 2: "))
sub3 = float(input("Enter marks in subject 3: "))

total = sub1 + sub2 + sub3
average = total / 3

print("Student:", name)
print("Total Marks:", total)
print("Average:", average)