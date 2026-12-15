a = int(input("Primer número: "))
b = int(input("Segon número: "))

if a > b:
    a, b = b, a

suma = 0
for i in range(a, b + 1):
    suma += i

print(f"La suma dels números entre {a} i {b} és {suma}")