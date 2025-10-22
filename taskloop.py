# Write a program that displays a numbers 1 to 50 inside a list.
number=list(range(1,50))
print(number)
# From 1 above display the ones divisible by 7 or 5 inside a list.

divisible=[]
for x in number:
    if x%5==0 or x%7==0:
        divisible.append(x)
    print(divisible)

# Find sum and average of values in the range between 10 to 40.
my_numbers=list(range(10,41))
# sum
total=0
for i in my_numbers:
    total=total+i
print(total)

average=total/len(my_numbers)
print(average)
# Put in a list the first 10 odd numbers between 10 to 50. 
x=list(range(10,51))
odd=[]
for i in x:
    if i%2!=0:
        odd.append(i)
        if len(odd)==10:
            break
print(odd)    
# write a program that takes a number as input and prints its multiplication table up to 10 using a for loop.
number=int(input('Enter the number: '))
my_list=list(range(11))

for num in my_list:
    mult=number*num
    print(f'{number}*')
# write a program that counts and prints the number of even numbers between 1 and 50 using a for loop
# ls1 = [ (“Jay”, ‘20’), (“Mo”, ‘30’), (“Mya”, ‘32’) ]
# Display the total quantity of the 3 above.
