my_set={10,20,30,40,50,60,60,30,20,40}

print(my_set)
print(type(my_set))


# days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
# print(days)
days = {"monday","tuesday","wednesday","thursday", "friday","saturday","sunday","sunday","sunday","sunday"}
print(days)
# Remove friday and sunday from the set using methods.
days.discard('friday')
days.discard('sunday')
print(days)
# Add them back to the set
days.add('friday')
days.add('sunday')
print(days)