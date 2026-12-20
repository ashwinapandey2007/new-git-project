# Use this playground to experiment with list methods, using Test Run
fruits = ["apple", "banana", "mango"]

print("Original list:", fruits)

fruits.append("orange")
print("After append:", fruits)

fruits.insert(1, "grapes")
print("After insert:", fruits)

fruits.remove("banana")
print("After remove:", fruits)

fruits.pop()
print("After pop:", fruits)

fruits.sort()
print("After sort:", fruits)

fruits.reverse()
print("After reverse:", fruits)

print("Index of mango:", fruits.index("mango"))

print("Count of apple:", fruits.count("apple"))

new_fruits = fruits.copy()
print("Copied list:", new_fruits)

fruits.clear()
print("After clear:", fruits)