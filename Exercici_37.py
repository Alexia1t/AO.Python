import random
import time

def intro():
    print("""En una època on els gegants governen Menorca. Nosaltres necessitem menjar,
    Estem seguint el rastre de l'olor del menjar, però ens trobem en una cruïa.
    Al final de cada camí hi ha un talaiot, en un viuen els gegants bons que ens convidaran
    i en l'altre són uns caníbals afamats, i ens menjaran just ens vegin.
    """)

def canviTalaiot():
    talaiot = ""
    while talaiot != "1" and talaiot != "2":
        talaiot = input("A quin Talaiot vols anar? Introdueixi 1 o 2: ")
    return talaiot

def trobada(canviTalaiot):
    print("T'estas apropant al talaiot...")
    time.sleep(2)
    print("Està fosc i és tenebrós...")
    time.sleep(2)
    print("Un gran gegant salta davant teu, t'agafa i ...")
    print("")
    time.sleep(2)
    gegantamic = random.randint(1, 2)
    if canviTalaiot == str(gegantamic):
        print("Et convida a menjar...")
        return True
    else:
        print("Se't menja d'un mos...ÑAMÑAMÑAM")
        return False

# Funció principal
partidaNova = "si"
while partidaNova == "s" or partidaNova == "si":
    punts = 0
    jugant = True
    intro()
    while jugant:
        nTalaiot = canviTalaiot()
        if trobada(nTalaiot):
            punts += 1
            print(f"Has guanyat! Punts acumulats: {punts}")
            continuar = input("Vols seguir cap a un altre talaiot? (si/no): ")
            if continuar != "s" and continuar != "si":
                jugant = False
        else:
            jugant = False
    print(f"\nFi de la partida. Punts aconseguits: {punts}")
    partidaNova = input("Vols tornar a mejar (jugar)? Introdueixi si o no: ")
    print("\n")