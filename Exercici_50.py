import random

def llista_20_elements():
    return [random.randint(1, 100) for _ in range(20)]

def hi_ha_duplicats(llista):
    return len(llista) != len(set(llista))

# Prova
llista = llista_20_elements()
print(llista)

if hi_ha_duplicats(llista):
    print("S'han generat elements duplicats.")
else:
    print("No hi ha elements duplicats.")