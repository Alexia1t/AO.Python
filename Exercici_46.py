n = input("Introdueix un número: ")

if n.isdigit():
    parells = [d for d in n if int(d) % 2 == 0]
    if parells:
        print("Dígits parells:", " ".join(parells))
    else:
        print("El número no té cap dígit parell.")
else:
    print("Has d'introduir un número enter positiu.")