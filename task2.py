## Task 2: Categories (Sets)

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Speaker"]

categories = [
    "Electronics",
    "Accessories",
    "Accessories",
    "Electronics",
    "Office",
    "Audio"
]

categories_set = set(categories)

print("Categories:", categories_set)

categories_set.add("Gaming")
categories_set.add("Electronics")

print("Updated Categories:", categories_set)

print("Office" in categories_set)

print("Total Unique Categories:", len(categories_set))