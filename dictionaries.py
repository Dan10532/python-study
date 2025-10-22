# creating a dictionary
my_dict={
  'name':'Kevin', 
  'age':25,
  'gender':'Male',
  'address':'254 kiambu'
 }
print(my_dict)
print(my_dict['age'])
print(my_dict['address'])

# adding or updating items
my_dict['city']='Nakuru'
print(my_dict)
my_dict['age']=40
my_dict['skills']=['HTML','CSS','JS','Python','Java']
print(my_dict['skills'])
print(my_dict['skills'][3]) 

mixed_data={
    'name':'Alex',
    'age':35,
    'height': 5.9,
    'is_employed':True,
    'hobbies':['cycling','reading'],
    'spouse':None,
    'address':{
        'city':'San Francisco',
        'zip':'94107',
        'coordinates': (37.7749, -122.4194)
},
'skills': {
    'programming': ['Python','JavaScript'],
    'tools': ['Git','Docker']
}
}
# display zip
print(mixed_data['address']['zip'])

# display  Docker
print(mixed_data['skills']['tools'][1])

# add country key to address
# mixed_data['address']['country']='Kenya'
print(mixed_data)
# add -400.123 to coordinates
coords = list(mixed_data['address']['coordinates'])  # Step 1: tuple → list
coords.append(-400.123)                              # Step 2: add value
mixed_data['address']['coordinates'] = tuple(coords) # Step 3: list → tuple

print(mixed_data['address']['coordinates'])

# update spouse to Jane
mixed_data['spouse']='Jane'
print(mixed_data)

