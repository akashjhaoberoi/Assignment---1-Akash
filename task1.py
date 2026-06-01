## Task 1: Product Collections (Lists & Tuples)

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer", "Speaker"]

sample_product = ("Laptop", 50000, "Electronics")

print("Second Product:", products[1])
print("Last Product:", products[-1])

products.append("Webcam")
products.append("Headphone")

print("Updated Products:", products)

sample_product = list(sample_product)
sample_product[1] = 55000
sample_product = tuple(sample_product)

print("Updated Sample Product:", sample_product)