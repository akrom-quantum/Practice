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
