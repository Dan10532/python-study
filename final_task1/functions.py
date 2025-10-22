def hello():
    print('Hello world')

hello()

# create a function that calculates the area of a circle

def area_of_circle(radius,pi):
    area=pi*radius**2
    return area


area_of_circle01=area_of_circle(21,3.142)
area_of_circle02=area_of_circle(100,3.142)

print(area_of_circle01)
print(area_of_circle02)