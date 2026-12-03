"""
Docstring for week-01-python.07_loops

Loops
repeat code multiple times
Loops let you repeat code without writing it multiple times. 
Instead of copying and pasting, 
you tell Python to repeat the code for you.

"""
# For loop

for i in range(5):
    print("Hello!")

for i in range(5):
    print(i)

for i in range(1,6):
    print(i)

for i in range(0,10,2):
    print(i)

language = "Nepali"
for i in language:
    print(i)

colors = ["red","blue","green"]
for color in colors:
    if color == "green":
        print(color+ " is in the list.")
    else:
        print("It is not in the list.")

# While loops: A while loop continues as long as a conditon is true:

age = 18

while age <21:
    print(f"Age: {age} So, they cannot drink!")
    age+=1


