#In this quiz, you’ll need to change the types of the input and output data in order to get the result you want.
#Calculate and print the total sales for the week from the data provided. Print out a string of the form "This week's total sales: xxx", where xxx will be the actual total of all the numbers. You’ll need to change the type of the input data in order to calculate that total.
mon_sales = "121"
tues_sales = "105"
wed_sales = "110"
thurs_sales = "98"
fri_sales = "95"

total_sales = int(mon_sales) + int(tues_sales) + int(wed_sales) + int(thurs_sales) + int(fri_sales)

print("This week's total sales: " + str(total_sales))

# Browse the complete list of string methods at:
# https://docs.python.org/3/library/stdtypes.html#string-methods
# and try them out here
name = "hello python"

print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())

# Write two lines of code below, each assigning a value to a variable


# Now write a print statement using .format() to print out a sentence and the 
#   values of both of the variables
name = "sita"
language = "Python"

print("My name is {} and I am learning {}.".format(name, language))