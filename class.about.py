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
