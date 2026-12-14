def filtrar_paraules(paraules, x):
    """Retorna les paraules amb més de x caràcters."""
    resultat = []
    for p in paraules:
        if len(p) > x:
            resultat.append(p)
    return resultat


print(filtrar_paraules(["Hola", "Ramis", "IES", "Paraula"], 4))  
print(filtrar_paraules(["a", "bb", "ccc"], 1))                    
print(filtrar_paraules(["a", "bb"], 5))
