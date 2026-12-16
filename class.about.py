''' CLASS 
    (1) What is a class?
    (2) ordinary vs static properties
    (3) special methods
'''

print("=============== What is a Class? ==============")
# class is a blueprint for creating objects (instances).
# structure > state constructor methods


class Person():
    # state
    message = "Class State Property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do?")

    def say_age(self):
        print(f"{self.name} says: I am {self.age}")

    @classmethod
    def explain(cls):
        print("Static Method Property Executed!")


person1 = Person("Marcus", 25)
person2 = Person("John", 30)
person3 = Person("Justin", 28)

# ordinary state properties
print("person1.name:", person1.name)

# ordinary method
person1.introduce()
person1.say_age()

print("=============== Ordinary & Static ==============")
# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()

print("=============== Special/Magic Methods  ==============")
# Python's most common special/magic methods are below
# __init__ __new__ __str__ __call__ __getitem__ __eq__ __len__ ...


class Car():
    # state
    description = "This class makes cars"

    # constructor
    def __new__(cls, *args):
        print("** __new__ **")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method
    def start_engine(self):
        print(f"the {self.name} started engine!")

    def stop_engine(self):
        print(f"the {self.name} stopped engine!")

    def __str__(self):
        return (f"{self.name} was produced in {self.year}")

    def __call__(self):
        print("Object is called as function!")
        return True


my_Car = Car("Ferrari", 2025)
my_Car.start_engine()
my_Car.stop_engine()

print("-------")
your_car = Car("Toyote", 2026)
print(your_car)
your_car()  # Call
response = your_car()  # Call
print("response:", response)
