"""
Docstring for week-01-python.06_if_statements

If statements
make decisions in your code.

If statements let your program make decisions. They check if something is true or false, then act accordingly.
Real-life logic:
IF it’s raining THEN take umbrella
IF battery < 20% THEN charge phone
IF password correct THEN allow access
"""

drivers_name = input("What is the name of the driver? ")
drivers_age = input(f"What is the age of {drivers_name}? ")
drivers_age = int(drivers_age)
road_test_exam = input(f"Did {drivers_name} pass the road exam (Y/N)?")
road_test_exam = road_test_exam.upper()

if road_test_exam == "Y" and drivers_age >=21:
    print(f"{drivers_name} can drive in the road.")
else:
    print(f"{drivers_name} cannot drive in the road.")

# if-elif-else chains
score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

# Nested If statements
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")