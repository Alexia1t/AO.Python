n = int(input("Introdueix un número menor de 100: "))

if n >= 100:
    print("El número ha de ser menor de 100.")
else:
    suma = 0
    actual = n - 4
    while actual > 0:
        suma += actual ** 2
        actual -= 4
    print(f"La suma dels quadrats és {suma}")