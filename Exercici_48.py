def esta_ordenada(llista):
    if llista == sorted(llista):
        return "està ordenada de forma ascendent"
    elif llista == sorted(llista, reverse=True):
        return "està ordenada de forma descendent"
    else:
        return "no està ordenada"

# Proves
print(esta_ordenada([3, 2, 1]))      # descendent
print(esta_ordenada([4, 5, 6]))      # ascendent
print(esta_ordenada([1, 3, 2]))      # no està ordenada
print(esta_ordenada([5, 5, 5]))      # ascendent (tots iguals)
print(esta_ordenada([]))             # ascendent (llista buida)