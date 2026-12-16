'''
OBJECTS
(1) What is an Object?
(2) Iterable objects & Range 
(3) Dictionary objects
(4) Error handling
'''

import array  # package/module
import math  # package/module
from math import ceil, asin  # function

print("=============== What is an Object? ==============")
# An object is a collection of data (state) and methods (behavior) that act on the data.
# In Python, everything is an object.
# An object is an instance of a class.

print(type("Hello World"))  # str
print(type(100))  # int
print(type(100.0))  # float
print(type(True))  # bool
print(type(array.array('i', [1, 2, 3])))  # array
print(type(math))  # module

# Paradigm - Object-Oriented Programming (OOP) & Functional Programming (FP)
# OOP Big 4 Concepts: Encapsulation, Abstraction, Inheritance, Polymorphism

result1 = math.ceil(97.7)  # call
print(f"the result1: {result1}")

result2 = math.ceil(98.7)  # call
print(f"the result2: {result2}")

print("=============== Error handling System ==============")
car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("passed here")
    # result2 = car_dict.speed
    result = car_dict["origin"]
    print("result:", result)

except Exception as err:
    print(f"Error occurred: {err}")
else:
    print("Executed successfully without any error")
finally:
    print("Finally closing block")
