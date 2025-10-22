# TASK 13: Using Python or PHP or Java or Ruby or JavaScript or C# or Go
# Write a program that takes the email and password as input from a user and checks if they are equal to “admin@mail.com” and password is “Admin@123” , if so then print  “Login is Successful” and if not print “Invalid username or password”. ONLY accept 3 tries after which it notifies you that you have been blocked.
valid_email='admin@mail.com'
valid_password='Admin@123'

for attempt in range(3):
   email=input('enter your email: ')
   password=input('enter your password: ')

if valid_email==email and valid_password==password:
    print('login is successful')

else:
    print('Invalid username or password')