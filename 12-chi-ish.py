products = ["Non", "Sut", "Tuxum", "Yog", "Shakar", "Guruch"]
products.remove("Sut")
products.append("Kartoshka")
products.insert(2, "Go'sht")

new_products = ", ".join(products)
print(new_products)
products.reverse()
print(products)