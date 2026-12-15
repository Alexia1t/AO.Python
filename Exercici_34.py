def nums_que_comencen_per(noms, lletra):
    comptador = 0
    for nom in noms:
        if nom.lower().startswith(lletra.lower()):
            comptador += 1
    return comptador

noms = ["Anna", "Pere", "Alex", "Maria", "Aina", "Marc"]
lletra = input("Introdueix una lletra: ")
print(f"Hi ha {nums_que_comencen_per(noms, lletra)} noms que comencen per {lletra}")