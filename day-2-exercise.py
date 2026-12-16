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

if op not in operations:
    print("Unknown operation")
elif op == "/" and num2 == 0:
    print("Cannot divide by zero")
else:
    print(operations[op](num1, num2))

# Task 6 Max of Three
first = int(input("Input first number: "))
second = int(input("Input second number: "))
third = int(input("Input third number: "))

if first > second and first > third:
    print(first)
elif second > first and second > third:
    print(second)
else:
    print(third)

# Task 7 Vowel or Consonant
char = input("Input a single character: ")
vowels = ["a", "e", "i", "o", "u"]
if any(vowel in char for vowel in vowels):
    print("Vowel")
else:
    print("Consonant")

# Task 8 Number Sign
sign = int(input("Input any signed number: "))
if sign > 0:
    print("Positive")
elif sign < 0:
    print("Negative")
else:
    print("Zero")

# Task 9 Divisibility Rules
divisor = int(input("Input a number: "))
if divisor % 3 == 0 and divisor % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")

# Task 10 Logical OR Check
print("This task checks if either numbers are positive")
firstNum = int(input("Input first number: "))
secondNum = int(input("Input second number: "))
if firstNum < 0 and secondNum < 0:
    print(False)
else:
    print(True)

# Task 11 Grade Converter
grade = int(input("Input a score out of 100: "))
if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
else:
    print("F")

# Task 12 Valid Triangle
side1 = int(input("Input first side length: "))
side2 = int(input("Input second side length: "))
side3 = int(input("Input third side length: "))
if side1 + side2 > side3 and side1 + side3 > side2 and side2 + side3 > side1:
    print("Valid triangle")
else:
    print("Invalid triangle")

# Task 13 User Authentication Sim
uname = input("Input your username: ")
password = input("Input your password: ")
if uname == "admin" and password == "123":
    print("Access Granted")
else:
    print("Access Denied")

# Task 14 Speeding Fine
speed = int(input("Input the speed you were going: "))
if speed < 81:
    print("$0 fine")
elif speed < 101:
    print("$100 fine")
else:
    print("$200 fine")

# Task 15 Range Checker
num15 = int(input("Input any number: "))
if num15 > 9 and num15 < 21:
    print(f"{num15} is within 10 and 20")
else:
    print(f"{num15} is not within 10 and 20")

# Task 16 Is Upper Checker
string16 = input("Input some text: ")
print(string16.isupper())

# Task 17 Weekday Finder
day = int(input("Input a number from 1-7: "))

if day < 1 or day > 7:
    print("Invalid, pick a number between 1-7")
else:
    name_of_day = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday",
    }
    print(name_of_day[day])

# Task 18 Boolean Inverter
val = input("Type true or false diddyblud: ")
if val.lower() == "false":
    val = True
    print(val)
elif val.lower() == "true":
    val = False
    print(val)
else:
    print("Invalid input bruv")

# Task 19 Temperature Advisory
temperature = int(input("Input the temperature: "))
if temperature < 0:
    print("Freezing")
elif temperature < 15:
    print("Cold")
elif temperature < 30:
    print("Warm")
else:
    print("Hot")

# Task 20 Quadratic Root Count
a = int(input("Input first coefficient: "))
b = int(input("Input second coefficient: "))
c = int(input("Input third coefficient: "))

discriminant = (b * b) - (4 * a * c)
if discriminant < 0:
    print("0 roots")
elif discriminant == 0:
    print("1 root")
else:
    print("2 roots")
