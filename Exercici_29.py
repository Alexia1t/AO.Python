def comptar_majuscules(cadena):
    """Retorna quantes lletres majúscules hi ha a la cadena."""
    comptador = 0
    for c in cadena:
        if c.isupper():
            comptador += 1
    return comptador


print(comptar_majuscules("Soc del Ramis"))     
print(comptar_majuscules("HOLA"))              
print(comptar_majuscules("hola"))              
print(comptar_majuscules("Python i Java"))
