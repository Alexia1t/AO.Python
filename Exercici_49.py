def hi_ha_duplicats(llista):
    return len(llista) != len(set(llista))

# Proves
print(hi_ha_duplicats([1, 2, 3, 4]))     # False
print(hi_ha_duplicats([1, 2, 3, 2]))     # True
print(hi_ha_duplicats([]))               # False