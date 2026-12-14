print("=============== number ==============")

# in JAVA. variable is a name storage location that holds a value.
# in Python, variable is a name that refers to an object in memory

count = 100
count_type = type(count)
print(f"the count: {count} is of type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)

print("=============== string ==============")
# METHODS: upper(), lower(), title(), capitalize(), replace(), split(), join(), strip(), find(), index(), count()

course = "AI Python Full Stack"
result = type(course)
print(f"the result (1): {result}")

result = course.title()
print(f"the result (2): {result}")

result = course.upper()
print(f"the result (3) : {result}")

result = course.replace("Full Stack", " Master Class")
print(f"the result (4) : {result}")
