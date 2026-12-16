''' FUNCTIONS
(1) Define & Call
(2) Parameter vs Argument
(3) Keyword & Default Arguments
(4) Scope

'''

print("======== Define (parameter) & Call ======== (argument)")
# build-in functions => type(), print()
# function - reusable block of code!
# instead of block {} in Java, Python uses indentation!

# Define -> parameter


def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# Call -> argument
result1 = greet('Marcus')
print("result1:", result1)

result2 = greeting('Martin')
print("result2:", result2)

print("======== Keyword & Default Arguments ========")

# Define


def give_greeting(name, age=18):
    print("give_greeting is executed")
    return f"Hello {name}, you are {age} years old"


# Call
result3 = give_greeting(name='Marcus', age=25)
print("result3:", result3)

result4 = give_greeting(name='Martin')
print("result4:", result4)

print("======== Scope ========")
# Scope - where a variable is accessible in the program

b = 100  # global variable #3

# Define


def calculate(a, b):  # 2
    c = a + b  # local variable #1
    print(f"the c value: {c}")


# Call
calculate(10, 20)
