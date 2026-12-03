"""
Docstring for week-01-python.03_data_types
Numbers
two types of numbers
Integer and Float or decimal numbers
"""
age = 25
gpa = 3.65
score = -2
price = 5.89
temperature = -1.3
pi = 3.14

# Basic math operations
total = 10 + 5 #addition
change = (-7.8) - 0.8 #Subtraction
area = 10 * 3 #Multiplication
half = 10 / 2 #division
squared = 5**2 
cubed = 5**3
print(total,change,area,half,squared,cubed)

# Regular division (always float)
result = 10 / 3    # 3.333...
print(type(result))
# Integer division (rounds down)
result = 10 // 3   # 3
print(type(result))

"""
Strings
Working with text in Python

What are strings?
Strings are text - any characters inside quotes. Python doesn’t 
care if you use single or double quotes, just be consistent.
"""
name = "Aryan" #Double quote string
role = "AI Engineer"
last_name ='KC' #Single quote string
paragragh = """
I am in a journey to become an AI Engineer.
I will become an AI Engineer in 2027.
"""
#Combining Strings
full_name = name + " " + last_name
print(full_name)
print(len(full_name))

#Converting to string
age = 25
message = "I am " + str(age) + " years old"
print(message)

#f-strings
print(f"My full name is {name} {last_name}")

long_dash = "-" * 19

"""
Booleans
True and False values for decisions

What are booleans?
Booleans are the simplest data type - they can only be True or False.
Think of them as yes/no answers.
"""

is_logged_in = True
is_admin = False

#Direct assignment
is_ready = True
#From Comparison
age = 18
can_vote = age>=18

"""
Comparison operators
These operators compare values and return True or False
"""
age = 25

# Equality
print(age == 25)     # True - equals
print(age != 30)     # True - not equals

# Greater/Less than
print(age > 20)      # True - greater than
print(age < 30)      # True - less than
print(age >= 25)     # True - greater or equal
print(age <= 25)     # True - less or equal

