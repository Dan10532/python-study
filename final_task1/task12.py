# TASK 12: Using Python or PHP or Java or Ruby or JavaScript
# Write a program that prints the largest of 4 inputs taken as input from a user.
# Once you learn functions,revisit this and write this code inside a function.

# Take inputs and convert them to integers
number = int(input("Enter first number: "))
number01 = int(input("Enter second number: "))
number02 = int(input("Enter third number: "))
number03 = int(input("Enter fourth number: "))

if number >= number01 and number >= number02 and number >= number03:
    print(f"The largest is {number}")
elif number01 >= number and number01 >= number02 and number01 >= number03:
    print(f"The largest is {number01}")
elif number02 >= number and number02 >= number01 and number02 >= number03:
    print(f"The largest is {number02}")
else:
    print(f"The largest is {number03}")

