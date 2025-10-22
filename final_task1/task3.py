# TASK 3: Using Python or PHP or Java or Ruby or JavaScript
# Write a program which gets a phone number from a form input or terminal. Validates the phone number by checking if it starts with +254.. or 07.. or 7… or 254.. or 01... or  1.. Convert the number to start with +254… 
# e.g if a user enters “0712345678”, the program should display “+254712345678”
# e.g if a user enters “0112345678”, the program should display “+254112345678”
# e.g if a user enters “712345678”, the program should display “+254712345678”

phone_number=input('enter your phone number: ')



if phone_number.startswith("+254"):
    # Already in correct format
    print(phone_number)

elif phone_number.startswith("254"):
    print("+" + phone_number)

elif phone_number.startswith("07") or phone_number.startswith("01"):
    print("+254" + phone_number[1:])   # remove leading 0

elif phone_number.startswith("7") or phone_number.startswith("1"):
    print("+254" + phone_number)

else:
    print("Invalid phone number format")
    

