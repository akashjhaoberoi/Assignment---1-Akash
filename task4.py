## Task 4: Combined Operations

catalog = [
    ("Laptop", 50000, "Electronics"),
    ("Mouse", 600, "Accessories"),
    ("Keyboard", 1200, "Accessories"),
    ("Monitor", 10000, "Electronics"),
    ("Printer", 8000, "Office"),
    ("Speaker", 2500, "Audio")
]

category_to_products = {}

for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []

    category_to_products[category].append(product)

largest_category = max(
    category_to_products,
    key=lambda category: len(category_to_products[category])
)

print("Category:", largest_category)
print("Products:", category_to_products[largest_category])