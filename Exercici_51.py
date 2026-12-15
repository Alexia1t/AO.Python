def elimina_duplicats(llista):
    nova = []
    for element in llista:
        if element not in nova:
            nova.append(element)
    return nova

# Proves
print(elimina_duplicats([1, 2, 2, 3, 1, 4]))        # [1, 2, 3, 4]
print(elimina_duplicats(["a", "b", "a", "c", "b"])) # ['a', 'b', 'c']