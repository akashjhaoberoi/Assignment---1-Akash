## Task 3: Product Pricing (Dictionaries)

price_dict = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1200,
    "Monitor": 10000,
    "Printer": 8000,
    "Speaker": 2500
}

price_dict["Webcam"] = 1500

price_dict["Mouse"] = 600

product = "Printer"

if product in price_dict:
    del price_dict[product]
else:
    print("Product not found")

average_price = sum(price_dict.values()) / len(price_dict)
print("Average Price:", average_price)

max_product = max(price_dict, key=price_dict.get)
min_product = min(price_dict, key=price_dict.get)

print("Highest Price Product:", max_product)
print("Lowest Price Product:", min_product)