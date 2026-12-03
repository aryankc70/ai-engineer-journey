"""
Docstring for week-01-python.08_lists

lists
Work with ordered collections

Lists are Python’s most versatile data structure. They’re like containers that can hold multiple items in a specific order.
Think of a list like:
A shopping list (milk, eggs, bread)
A to-do list (tasks in order)
A playlist (songs in sequence)

"""

things_to_buy = ["banana","avacado","butter","chicken","bacon","Pork"]
numbers = [1,2,3,4,5,6]
mixed = ["Aryan",62,"Alisha",0.56,True,"Love"] #Different data types

# Lists use square brackets [] and items are separated by commas. 
# You can mix different data types in the same list!
# Accessing items
print(things_to_buy[0])
print(things_to_buy[5])
print(things_to_buy[0:4])
print(things_to_buy[-4])
print(things_to_buy[4:])

# Changing list
things_to_buy[0] = "Broccoli"
print(things_to_buy)

# add an item
things_to_buy.append("apple")
# insert at position
things_to_buy.insert(1,"orange")
print(things_to_buy)

things_to_buy.remove("butter")
last = things_to_buy.pop() # remove and returns last item
del things_to_buy[3]
print(things_to_buy)

# list methods
numbers = [3, 1, 4, 1, 5, 9]

# Information
print(len(numbers))         # 6 (length)
print(numbers.count(1))     # 2 (count occurrences)
print(numbers.index(4))     # 2 (find position)

# Sorting
numbers.sort()              # Sort in place
print(numbers)              # [1, 1, 3, 4, 5, 9]

numbers.reverse()           # Reverse order
print(numbers)              # [9, 5, 4, 3, 1, 1]

# Copy
new_list = numbers.copy()   # Create a copy

# Checking list
fruits = ["apple", "banana", "orange"]

# Check if item exists
if "apple" in fruits:
    print("Found apple!")

# Check if list is empty
if fruits:
    print("List has items")
else:
    print("List is empty")