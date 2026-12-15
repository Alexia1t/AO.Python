def demanar_valor(missatge, minim, maxim):
    while True:
        valor = float(input(missatge))
        if minim <= valor <= maxim:
            return valor
        print(f"El valor ha d'estar entre {minim} i {maxim}.")

capital = demanar_valor("Quantitat a sol·licitar (50000-800000 €): ", 50000, 800000)
interes = demanar_valor("Interès (0.5-13 %): ", 0.5, 13)
anys = int(demanar_valor("Número d'anys (3-40): ", 3, 40))

c_final = capital * (1 + interes / 100) ** anys
print(f"El capital final després de {anys} anys serà de {c_final:.2f}€")