"""
Docstring for week-01-python.04_operators

Operators
Math, comparisons and logic in Python
Operators are symbols that perform operations on values. 
Think of them as the “verbs” of programming - they make things happen!
"""

# Arithmetic operators
print(10+4)
print(10-4)
print(10*4)
print(10/4)

print(10//4)
print(10%4)
print(6**4)

# Python follows math rule(PEDMAS)
# parenthesis, exponential, division, multiplication, addition, subtraction

age = 18

print(age == 18)    # True  - Equal to
print(age != 21)    # True  - Not equal to
print(age > 17)     # True  - Greater than
print(age < 20)     # True  - Less than
print(age >= 18)    # True  - Greater than or equal
print(age <= 18)    # True  - Less than or equal

age = 25
has_license = True

# AND - both must be true
can_drive = age >= 16 and has_license
print(can_drive)  # True

# OR - at least one must be true
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend)  # True

# NOT - reverses the value
is_adult = age >= 18
is_child = not is_adult
print(is_child)  # False

# AND: Both must be True
print(True and True)    # True
print(True and False)   # False
print(False and False)  # False

# OR: At least one must be True  
print(True or False)    # True
print(False or False)   # False

# NOT: Flips the value
print(not True)         # False
print(not False)        # True

# Instead of:
score =0
score = score + 10

# Write:
score += 10

# Works with all operators
x = 10
x += 5    # x is now 15
x *= 2    # x is now 30