products = ["Non", "Olma", "Sut", "Tuxum", "Guruch"]
products.extend(["Choy", "Shakar", "Olma"])
products.insert(0, "Un")
products.remove("Sut")
products[1] = "Qahva"

count = len(products)
print("Mahsulotlar soni:", count)
count2 = products.count("Olma")
print("Olma soni:", count2)

products.sort()
print("Alifbo tartibida:", products)

products_copy = products.copy()
products_copy.append("Sharbat")
print("Nusxaga yangi mahsulot qo'shilgach:", products_copy)

products_1 = ", ".join(products)
print("Barcha mahsulotlar:", products_1)