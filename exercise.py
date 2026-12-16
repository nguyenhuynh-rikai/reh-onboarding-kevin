# # Task 1 Basic Input
# name = input("Please enter your name: ")
# print("Hello, " + name + "!")

# # Task 2 Convert String to Int
# number = input("Please enter a number: ")
# number = int(number) + 5
# print(number)

# # Task 3 Tip Calculator
# bill_amount = float(input("Please enter the bill amount: "))
# tip_percentage = float(input("Please enter the tip percentage: "))
# tip_amount = bill_amount * (tip_percentage / 100)
# print(tip_amount)

# # Task 4 Upper Case Conversion
# text = input("Please enter lowercased text: ")
# print(text.upper())

# # Task 5 Lower Case Conversion
# text = input("Please enter uppercased text: ")
# print(text.lower())

# # Task 6 Strip Whitespace
# text = input("Please enter text with whitespace: ")
# print(text.strip())

# # Task 7 String Replace
# text = input("Please enter text containing the word apple: ")
# print(text.replace("apple", "banana"))

# # Task 8 String Length
# text = input("Please input text to count length: ")
# print(len(text))

# # Task 9 String Slicing First Three
# text = input("Please input text longer than 3 characters: ")
# print(text[0:3])

# # Task 10 String Slicing Last Three
# text = input("Please input text longer than 3 characters: ")
# print(text[-3:])

# # Task 11 Reverse String
# text = input("Please input text to be reversed")
# print(text[::-1])

# # Task 12 Middle Slicing
# text = input("Please input text longer than 5 characters: ")
# print(text[2:5])

# # Task 13 Formatted F-String
# name = input("Please input a name: ")
# score = input("Please input a score: ")
# print(f"{name} scored a {score}")

# # Task 14 Check Substring
# text = input("Please input text (may have the word code): ")
# print("code" in text)

# # Task 15 Count Character
# text = input("Please input text: ")
# char = input("Please input a single character: ")
# print(text.count(char))

# # Task 16 String Initials
# full_name = input("Please input your full name: ")
# initials = full_name[0].upper()

# for i, char in enumerate(full_name):
#     if char == " ":
#         initials += "."
#         initials += full_name[i + 1].upper()

# print(initials)

# Task 17 Format Percentages
percent = float(input("Please input a decimal number below 1: "))
print(str(percent * 100) + "%")

# Task 18 Type Casting Float
num = input("Please input a decimal number: ")
num = float(num) * 2
print(num)

# Task 19 Chained Slicing & Case
text19 = input("Please input text longer than 4 characters: ")
print(text19[0:4].lower())

# Task 20 Split String
list_of_stuff = input("Please input a list of anything, separated by commas: ")
real_list = [item.strip() for item in list_of_stuff.split(",")]

print(real_list)
