import random

codi = [str(random.randint(0, 9)) for _ in range(4)]
intents = 0

print("He pensat un codi de 4 xifres. Intenta endevinar-lo!")

while True:
    jugada = input("Introdueix un codi de 4 xifres: ")
    if len(jugada) != 4 or not jugada.isdigit():
        print("Has d'introduir exactament 4 xifres.")
        continue

    intents += 1
    jugada = list(jugada)

   
    encerts = sum(1 for i in range(4) if jugada[i] == codi[i])

  
    en_comu = sum(min(jugada.count(d), codi.count(d)) for d in set(jugada))
    coincideixen = en_comu - encerts

    if encerts == 4:
        print(f"Enhorabona! Has endevinat el codi en {intents} intents.")
        break

    print(f"Encertats: {encerts} | Coincideixen: {coincideixen}")