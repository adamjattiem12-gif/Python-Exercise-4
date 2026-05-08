# Question 1
fruits = ["Apple", "Banana", "Mango"]
for fruit in fruits:
    print(fruit)

# Question 2
number = 5
while number > 0:
    print(number)
    number -= 1

# Question 3
for i in range(1, 11):
    print(i * i)

# Question 4
import random
colours = ["Red", "Blue", "Yellow", "Orange", "Purple"]
for i in range(3):
    random_colours = random.choice(colours)
    print(random_colours)

# Question 5
import math_operations  # type: ignore

while True:
    operation = input("Enter an operation (+, -, *, /) or quit to exit: ")
    if operation == "quit":
        print("Goodbye")
        break
    if operation in ("+", "-", "*", "/"):
        num_1 = float(input("Enter first number: "))
        num_2 = float(input("Enter second number: "))
        if operation == "+":
            result = math_operations.add(num_1, num_2)
        elif operation == "-":
            result = math_operations.subtract(num_1, num_2)
        elif operation == "*":
            result = math_operations.multiply(num_1, num_2)
        elif operation == "/":
            result = math_operations.divide(num_1, num_2)
        print("Result:", result)
    else:
        print("Invalid operation. Try again.")