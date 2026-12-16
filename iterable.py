print("=============== Iterable objects & Range ==============")
# Iterable objects are objects that can be iterated (looped) over.
# Examples of iterable objects: list, tuple, set, dictionary, string, range, map, filter, zip, etc.

range_obj = range(3)
print(f"the range_obj: {range_obj}")

for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the ele: {ele}")

print("=============== Dictionary objects ==============")
# Dictionary objects are unordered collections of key-value pairs.
# Dictionary objects are mutable (can be changed).
# Dictionary is JSON object in Python.
person = {
    "name": "Marcus",
    "age": 25,
    "single": True,
    "city": "Gyeongsan"
}
person_obj = dict(name="Marcus", age=25, single=True, city="Gyeongsan")
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

# Accessing values in a dictionary object
# method 1: using key
name = person_obj["name"]
print(f"the name: {name}")

# method 2: using get() method
age = person_obj.get("age")
hobby = person_obj.get("hobby", "Football")  # default value if key not found
balance = person_obj.get("balance", 1000)  # default value if key not found
print(f"the age: {age}, the hobby: {hobby}, the balance: {balance}")

# hobby = person_obj["hobby"]
# print(f"the hobby: {hobby}")  # KeyError: 'hobby'

del person_obj["single"]  # delete key-value pair
for key in person_obj:
    print(f"the key: {key} => the value: {person_obj[key]}")
