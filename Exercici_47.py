def eliminarcapicua(llista):
    return llista[1:-1]

# Proves
print(eliminarcapicua([1, 2, 3, 4, 5]))   # [2, 3, 4]
print(eliminarcapicua(["a", "b", "c"]))   # ['b']
print(eliminarcapicua([1, 2]))            # []
print(eliminarcapicua([1]))               # []