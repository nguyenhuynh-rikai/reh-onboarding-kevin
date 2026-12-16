# Task 1 Even or Odd
num = int(input("Input an integer: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Task 2 Pass or Fail
grade = int(input("Input a score out of 100: "))
if grade < 50:
    print("Pass")
else:
    print("Fail")

# Task 3 Age Category
age = int(input("Input your age: "))
if age < 12:
    print("Child")
elif age < 20:
    print("Teen")
else:
    print("Adult")
