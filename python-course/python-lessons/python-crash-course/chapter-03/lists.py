# Creating

# This is a list
bicycles = ['Trek', 'Cannondale', 'redline', 'Specialized']
print(bicycles)

motorcycles = ['Honda', 'Yamaha', 'Suzuki']
print(motorcycles)

# Reading

# Acessing an element in a list
print(bicycles[2])

# Using title method() to show the result formated
print(bicycles[2].title())

# Showing the last item of a list just using negative numbers
print(bicycles[-1])

# Updating
motorcycles[0] = 'Ducati'
print(motorcycles)

# Adding an Element on a list
motorcycles.append('Honda')

# Inserting on a specific position
motorcycles.insert(0, 'Kawasaki')
print(motorcycles)

# Deleting

# removing an item at a specific position 
del motorcycles[2]
print(motorcycles)

# removing the last item using pop() method
popped_motocycle = motorcycles.pop()
print(motorcycles)
print(popped_motocycle)

# popping items from any position in a list
