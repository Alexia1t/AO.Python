def llista_a_diccionari(llista):
    return {valor: index for index, valor in enumerate(llista)}

print(llista_a_diccionari(("casa", "cotxe", "cadira", "taula")))