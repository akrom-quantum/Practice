print("=============== number ==============")

# in JAVA. variable is a name storage location that holds a value.
# in Python, variable is a name that refers to an object in memory

count = 100
count_type = type(count)
print(f"the count: {count} is of type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
