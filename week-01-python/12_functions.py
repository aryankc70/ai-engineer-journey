"""
Functions
Create a reusable blocks of code.

Think of functions like:
A recipe you can follow multiple times
A machine that takes input and produces output
A named shortcut for complex operations
"""

def greet(name):
    print(f"Hello {name}, how are you doing today?")
    pass

first_name = input("What is your name?: ")
greet(first_name)

# functions with logic
def check_lights():
    lights_on = False
    if lights_on:
        print("Please turn off the lights")
    else:
        print("Very Good!")


check_lights()

def add_to_total(current_total, tax_amount):
    return current_total+tax_amount

total = 300
tax = 30
print(add_to_total(total,tax))

def check_odd(list=None):
    odd_numbers = []
    for numnber in list:
        if numnber % 2 != 0:
            print(f"{numnber} is an odd number.")
            odd_numbers.append(numnber)
        else:
            continue
    return odd_numbers


numbers = [1,2,3,4,5,6,7,8,9,10,11]
check_odd(numbers)