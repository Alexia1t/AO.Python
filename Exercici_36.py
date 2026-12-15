def es_de_traspas(any):
    return (any % 4 == 0 and any % 100 != 0) or any % 400 == 0

for a in [2024, 1900, 2000, 2023]:
    print(a, "és de traspàs" if es_de_traspas(a) else "no és de traspàs")