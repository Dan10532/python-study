# create  a list of students
students=['Alex','Mike','Mary','Ivy','Brian']
print(students)

# indexing
print(students[4])

# slicing extracting a part of a list
print(students[1:4])

# list of fruits
fruits=['Mango','Banana','Apple','oranges','tomato']

# display the type fruits
print(type(fruits))

# display apple
print(fruits[2])

# display apple and oranges
print(fruits[2:4]) 

# topic lists
# update apple to lemon
fruits[2]='lemon'
print(fruits)

my_list=['Alex','Shaw',[10,20,[1,2,3,4,5,6],40],100,199.26,False,True]
print(my_list[2][1])
print(my_list[2][2][4])

# in operator use to check membership (returns boolean)
print('Brian' in my_list)

# colors
colors=['red','yellow','blue','purple']
# update yellow to green
colors[1]='green'
print(colors)

info= ['john','doe',[5,10,[100,200,300],20],55.5,True]
# display 20
print(info[2][3])

# display 200
print(info[2][2][1])