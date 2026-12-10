# Pattern 1: Import the whole module
import math
# Now use: math.sqrt(16)

# Pattern 2: Import specific items from a module
from math import sqrt, pi
# Now use: sqrt(16)

math.sqrt(16)

print(sqrt(4))
print(pi*1)

"""
import math - brings in the entire math toolbox
from math import sqrt - takes just the sqrt tool from the math toolbox
"""

# Import entire module
import random

# Use module functions
number = random.randint(1, 10)
choice = random.choice(["apple", "banana", "orange"])
print(number)

# Date and time
import datetime
right_now = datetime.date.today()
print(right_now)


import os

current_dir = os.getcwd()
print(current_dir)

import json

data = {
    "name":"Aryan",
    "age" : 24
}

json_string = json.dumps(data)
print(json_string)

# Import entire module
import math
result = math.sqrt(16)

# Import specific functions
from math import sqrt, pi
result = sqrt(16)
circle_area = pi * radius ** 2

# Import with alias
import pandas as pd
df = pd.DataFrame(data)

# Import everything (avoid this!)
from math import *