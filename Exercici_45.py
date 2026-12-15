n = input("Introdueix un número: ")

if n.isdigit():
    suma = sum(int(d) for d in n)
    tipus = "parell" if suma % 2 == 0 else "senar"
    print(f"La suma dels dígits és {suma}, que és {tipus}")
else:
    print("Has d'introduir un número enter positiu.")