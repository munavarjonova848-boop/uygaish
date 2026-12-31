players = [
    "Messi", "Ronaldo", "Neymar",
    "Mbappe", "Messi", "Haaland",
    "Ronaldo", "Messi"
]
count = players.count("Messi")
print('Messi soni:', count)
count2 = players.count("Ronaldo")
print('Ronaldo soni:', count2)
index = players.index("Messi")
print('Birinchi Messi indeksi:', index)

players.remove("Neymar")
players.sort()
print("ALifbo bo'yicha ro'yxat:", players)