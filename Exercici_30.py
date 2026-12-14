def binari_a_enter(binari):
    """Converteix una cadena de 0 i 1 en un número enter."""
    resultat = 0
    for bit in binari:
        resultat = resultat * 2 + int(bit)
    return resultat


print(binari_a_enter("101"))        
print(binari_a_enter("1111"))       
print(binari_a_enter("10000000"))   
print(binari_a_enter("0"))          

# Versió com a programa interactiu:
numero = input("Introdueix un número binari: ")
print("En decimal és:", binari_a_enter(numero))
