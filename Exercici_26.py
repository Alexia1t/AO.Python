def gran_llista(llista):
    """Retorna el número més gran de la llista."""
    major = llista[0]
    for x in llista:
        if x > major:
            major = x
    return major


print(gran_llista([3, 4, 2, 3, 10]))   
print(gran_llista([-5, -2, -9]))       
print(gran_llista([7]))
