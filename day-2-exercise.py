# Task 1 Even or Odd
num = int(input("Input an integer: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Task 2 Pass or Fail
grade = int(input("Input a score out of 100: "))
if grade < 50:
    print("Fail")
else:
    print("Pass")

# Task 3 Age Category
age = int(input("Input your age: "))
if age < 12:
    print("Child")
elif age < 20:
    print("Teen")
else:
    print("Adult")

# Task 4 Leap Year Check
year = int(input("Input a leap year: "))
check = False
if (year % 4 == 0 and year % 100 != 0) or (year % 100 == 0 and year % 400 == 0):
    check = True
print(check)

# Task 5 Simple Calculator
import operator

num1 = float(input("Input first number: "))
num2 = float(input("Input second number: "))
op = input("Enter an operation: ")

operations = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}

if op == "+":
    print(float(num1 + num2))
elif op == "-":
    print(float(num1 - num2))
elif op == "*":
    print(float(num1 * num2))
elif op == "/":
    if num2 == 0:
        print("Cannot divide by zero")
    else:
        print(float(num1 / num2))
else:
    print("Unknown operation")
