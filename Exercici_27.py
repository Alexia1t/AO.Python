def paraula_mes_llarga(paraules):
    """Retorna la paraula amb més caràcters."""
    llarga = paraules[0]
    for p in paraules:
        if len(p) > len(llarga):
            llarga = p
    return llarga


print(paraula_mes_llarga(["Hola", "Ramis", "IES", "Paraula"]))  
print(paraula_mes_llarga(["a", "bb", "ccc"]))
