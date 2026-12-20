## You may test any code out here. Use Test Run to see your output
# Creating a set
numbers = {10, 20, 30, 40, 50}
print("Original set:", numbers)

# add() - Add an element
numbers.add(60)
print("After add:", numbers)

# update() - Add multiple elements
numbers.update([70, 80])
print("After update:", numbers)

# remove() - Remove an element
numbers.remove(20)
print("After remove:", numbers)

# discard() - Remove an element safely
numbers.discard(30)
print("After discard:", numbers)

# pop() - Remove a random element
numbers.pop()
print("After pop:", numbers)

# len() - Count elements
print("Length:", len(numbers))

# Check membership
print("Is 40 present?", 40 in numbers)

# Creating another set
even = {10, 40, 60, 90}

# Union - Combine sets
print("Union:", numbers.union(even))

# Intersection - Common elements
print("Intersection:", numbers.intersection(even))

# Difference - Elements in first set but not second
print("Difference:", numbers.difference(even))

# Clear - Remove all elements
numbers.clear()
print("After clear:", numbers)