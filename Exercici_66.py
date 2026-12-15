def coincidencies(llista):
    return sum(1 for index, valor in enumerate(llista) if index == valor)

print(coincidencies([0, 2, 3, 3, 4])) 