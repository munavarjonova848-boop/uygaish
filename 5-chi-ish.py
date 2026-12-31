cities = ["Tashkent", "Farg'ona", "Andijon", "Namangan"]

new_cities = cities.copy()
new_cities.extend(["Buxoro", "Samarqand"])
new_cities.pop(0)
print(new_cities)
print(cities)