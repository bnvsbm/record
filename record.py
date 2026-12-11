dict1 = {'Maths': 10, 'English': 8, 'Science': 9}
print(dict1)
dict1.pop('Science')

d1 = {1:78, 2:56, 3:55, 4:77}

d1[3] = 99

print(d1)

key_temp = int(input('Enter the roll number you want to update:'))

value_temp = int(input('Enter the marks you want to update for above roll number:'))

d1[key_temp] = value_temp

print(d1)