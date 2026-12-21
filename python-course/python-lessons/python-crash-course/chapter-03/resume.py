# this is a list
list = ['cheese', 'bread', 'milk']
print(list)

# you could access an element in a list by doing
print(list[0])
print(list[-1])

# you could change an element in a list by doing
list[1] = 'pasta'
print(list)

# adding an element in a list on the last position
list.append('bread')
print(list)

# adding an element in any position
list.insert(0, 'sushi')
print(list)

# you could remove an element of a list by doing
del list[3]
print(list)

