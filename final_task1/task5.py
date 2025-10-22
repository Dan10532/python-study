# TASK 5: Using Python or PHP or Java or Ruby or JavaScript
# Implement a program that takes 3 users  inputs from the terminal or the Browser, and stores them in three variables. Return the largest of the three. Do this without using the the inbuilt max () function!
# The goal of this exercise is to think about some internals that programs normally take care of for us. 
marks=int(input('enter your marks: '))
marks01=int(input('enter your marks: '))
marks02=int(input('enter your marks: '))

# Compare manually
if marks >= marks01 and marks >= marks02:
    largest = marks
elif marks01 >= marks and marks01 >= marks02:
    largest = marks01
else:
    largest = marks02

# Using f-string for output
print(f"The largest marks is: {largest}")


