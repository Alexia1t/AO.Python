any_actual = int(input("Any actual: "))
persones = []

for i in range(4):
    nom = input(f"Nom de la persona {i + 1}: ")
    naixement = int(input(f"Any de naixement de {nom}: "))
    persones.append((nom, naixement))

print(f"\nAny actual {any_actual}")
print(f"{'Nom':<15}{'Data naixement':<18}{'Anys que farà aquest any'}")
for nom, naixement in persones:
    print(f"{nom:<15}{naixement:<18}{any_actual - naixement}")