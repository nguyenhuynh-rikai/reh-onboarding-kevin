# Task 1 Basic Input
name = input("Please enter your name: ")
print("Hello, " + name + "!")

# Task 2 Convert String to Int
number = input("Please enter a number: ")
number = int(number) + 5
print(number)

# Task 3 Tip Calculator
bill_amount = float(input("Please enter the bill amount: "))
tip_percentage = float(input("Please enter the tip percentage: "))
tip_amount = bill_amount * (tip_percentage / 100)
print(tip_amount)

# Task 4 Upper Case Conversion
text = input("Please enter some text: ")
upper_text = text.upper()
print(upper_text)
