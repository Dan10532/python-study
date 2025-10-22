# Convert a float to an integer with an inbuilt function in Python
# temp = 56.8926 to 57
temp = 56.8926
temp_int = round(temp)
print(temp_int) 
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89 
temp=56.8926
temp_2dp=round(temp, 2)
print(temp_2dp)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893 
temp=56.8926
temp_3dp=round(temp, 3)
print(temp_3dp)
# Convert the float below to give the results as follows
# temp=56.8926 to 8.926 
temp=56.8926
# convert to string 56.8926
temp=str(temp)
# slicing
temp=temp[3:]
temp=temp[0]+'.'+temp[1:]
# string to float
temp=float(temp)
print(temp)
# NB: Use string  slice & concatenation, but have result as float 
