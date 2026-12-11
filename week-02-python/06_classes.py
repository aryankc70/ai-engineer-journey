"""
Classes
Create your own data types

What is object-oriented programming?
Object-oriented programming (OOP) is a way to organize code 
by grouping related data and functions together. 
Instead of having separate variables and functions scattered around, 
you bundle them into objects.

A class is a blueprint for creating objects. It defines: 
Attributes: What data the object stores
Methods: What the object can do?

How classes work
Working with classes follows a simple pattern:
Define the class - Create a blueprint with the class keyword
Add an __init__ method - Set up initial data when objects are created
Create instances - Make actual objects from your class
Access the data - Use the attributes you defined
"""

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    
    def bark(self):
        print("Bark Bark!!!")


dog1 = Dog(name="Buddy",breed="Golden Retriver")
dog2 = Dog(name="Tony",breed="German Shephard")

dog1.bark()