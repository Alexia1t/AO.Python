def sumar_llista(llista):
    """Suma tots els valors de la llista."""
    total = 0
    for x in llista:
        total += x
    return total


def multiplicar_llista(llista):
    """Multiplica tots els valors de la llista."""
    producte = 1
    for x in llista:
        producte *= x
    return producte


print(sumar_llista([1, 2, 3, 4]))          
print(sumar_llista([5, -2, 7]))            
print(sumar_llista([]))                    
print(multiplicar_llista([1, 2, 3, 4]))    
print(multiplicar_llista([2, 5, 10]))      
print(multiplicar_llista([]))
