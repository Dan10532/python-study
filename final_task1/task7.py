
# TASK 7: Using Python or PHP or Java or Ruby or JavaScript
# Write that prompts the user to input student marks. The input should be between 0 and 100.Then output the correct grade: 
# A > 79 , B - 60 to 79, C  > 49 to 59, D - 40 to 49, E - less 40
student_marks = int(input("Enter your marks (0 - 100): "))

if student_marks in range(0, 101): 
    if student_marks > 79:
        print("Grade: A")
    elif student_marks >= 60:
        print("Grade: B")
    elif student_marks >= 50:
        print("Grade: C")
    elif student_marks >= 40:
        print("Grade: D")
    else:
        print("Grade: E")
else:
    print("Invalid input! Marks should be between 0 and 100.")

