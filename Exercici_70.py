def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Atenció: s'ha intentat dividir per zero!")
        return None

print(dividir(10, 2))  # 5.0
print(dividir(10, 0))  # Muestra el aviso y devuelve None