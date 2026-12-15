n = int(input("Introdueix un número (1-900000): "))

if 1 <= n <= 900000:
    print(f"El número {n} té {len(str(n))} dígits")
else:
    print("El número ha d'estar entre 1 i 900000.")