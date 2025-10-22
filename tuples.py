my_tuple=(10,20,30,40,50)
print(type(my_tuple))
print(my_tuple[3])

# convert the tuple into a list using list() function
my_tuple=list(my_tuple)
print(type(my_tuple))

# convert back to tuple using tuple() function
my_tuple=tuple(my_tuple)
print(my_tuple)

# create a tuple days of the week
week=('Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday')

# display friday
print(week[4])

# display tuesday to friday
# convert the tuple into a list using list()
week=list(week)
week[1]='Friday'

# change sunday to sun
week.pop()
week.insert(7,'sun')
print(week)
