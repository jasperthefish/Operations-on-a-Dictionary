# Write a program to create a dictionary and perform the following operations on that dictionary.

fruits = {"red":"strawberry", "yellow":"pineapple", "black": "blackberry", "orange":"mango", "blue":"blueberry"}

print(fruits.get("black"))
print(fruits.keys())
print(fruits["orange"])
fruits["purple"] = "grape"
print(fruits)
fruits.clear()
print(fruits)