def crear_llista_fitxer(nom_fitxer):
    with open(nom_fitxer, "r", encoding="utf-8") as f:
        return f.read().split()

# Prova: primer creem un fitxer d'exemple
with open("exemple.txt", "w", encoding="utf-8") as f:
    f.write("Hola això és una prova\nde lectura de fitxer")

print(crear_llista_fitxer("exemple.txt"))
# ['Hola', 'això', 'és', 'una', 'prova', 'de', 'lectura', 'de', 'fitxer']