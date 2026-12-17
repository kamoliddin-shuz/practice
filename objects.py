''' OBJECTS
(1) What is object
(2) Iterable objects & RANGE
(3) DICTIONARY
(4) Error handling system
'''

import array # package/module
import math # package
from math import ceil
print("===== What is object =====")
# An object has state and method properties.
# Everything is object in Python!

print(type('Hello World!'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigm > Functional Programming & OOP
# OOP 4 CONCEPTS > Abstraction | Encapsulation | Inheritance | Polimorphism
result1 = math.ceil(97.7) # CALL
print("result1:", result1)

result2 = ceil(96.1)
print("result2:", result2)


print("===== Error handling system =====")
car_dict = {"brand": "BMW", "model": "X5", "year": 2020}

try:
    print("Passed here!")
    a = car_dict.speed
    result = car_dict["brand"]
    print("result:", result)
except KeyError as err:
    print("Any origin was not found:", err)
except AttributeError as err:
    print("Any speed was not found:", err)
else:
    print("Correct!")
finally:
    print("Final clothing logic")


