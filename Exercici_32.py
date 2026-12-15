def mostrar_majors_que(tupla, limit):
    for num in tupla:
        if num > limit:
            print(num)

# Programa de prova
valors = input("Introdueix els números separats per espais: ").split()
tupla = tuple(int(v) for v in valors)

print("Majors de 18:")
mostrar_majors_que(tupla, 18) 