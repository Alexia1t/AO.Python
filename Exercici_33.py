def nums_que_comencen_per(noms):
    comptador = 0
    for nom in noms:
        if nom.lower().startswith("a"):
            comptador += 1
    return comptador

print(nums_que_comencen_per(["Anna", "Pere", "Alex", "Maria", "Aina"])) 