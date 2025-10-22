fruits= ['apple','banana','Mango','oranges','lemon']
for i in fruits:
    print(i)
#create a list of numbers btwn 1 to 500 only display numbers divisible by 5
numbers=list(range(1,501))
odd_numbers=[]


for i in numbers:
   if i%5==0:
       odd_numbers.append(i)

print(odd_numbers)

numbers_2=list(range(1,100))
divisble_by7=[]
for i in numbers_2:
    if i%7==0:
        divisble_by7.append(i)
print(divisble_by7)
    


    