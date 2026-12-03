"""
Docstring for week-01-python.05_string_manipulation

String Manipulation
advanced text operations
"""
first_name = "Aryan"
last_name = "KC"
role = "AI Engineer"

#using '+'
print(first_name+" "+last_name+" is an "+role)

# using f-strings
print(f"{first_name} {last_name} is an {role}.")

# repitation
star = "*"
stars = star * 10  # "**********"

separator = "-" * 20  # "--------------------"

# String Methods
# Changing Case
text = "Python programming"

print(text.upper())
print(text.lower())
print(text.title())

# Cleaning Strings

headline = " AI engineer role is Transforming.     "
print(headline.strip())  # removes whitespaces

price = "$40.89"
price = price.strip("$")
price_after_tax = float(price) + 0.59
print(price)
print(price_after_tax)

sentence = "I love to watch soccer. I love to play soccer."
print(len(sentence))
print("soccer" in sentence)
print(sentence.startswith("I"))
print(sentence.endswith("soccer."))
print(sentence.find("play"))

print(sentence.count("soccer"))

new_sentence = sentence.replace("soccer","football")
print(new_sentence)
