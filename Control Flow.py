number = int(input("Enter a positive number: "))

# If-else
if number > 0:
    print("Positive Number")
else:
    print("Not a positive number")

# Even or Odd
if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# For loop
print("\nMultiplication Table:")

for i in range(1, 11):
    print(number, "x", i, "=", number * i)

# While loop
print("\nCounting from 1 to 5:")

i = 1
while i <= 5:
    print(i)
    i += 1

# Break and Continue
print("\nUsing Continue:")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("\nUsing Break:")

for i in range(1, 6):
    if i == 4:
        break
    print(i)