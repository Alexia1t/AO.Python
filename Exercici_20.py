def invertir(cadena):
    """Retorna la cadena invertida."""
    resultat = ""
    for caracter in cadena:
        resultat = caracter + resultat
    return resultat


print(invertir("Soc del Ramis"))  
print(invertir("Python"))          
print(invertir("a"))               
print(invertir(""))
