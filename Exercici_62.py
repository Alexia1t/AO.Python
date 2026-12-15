from functools import reduce

def Passar_a_Numero(llista):
    return reduce(lambda acumulat, digit: acumulat * 10 + digit, llista)

print(Passar_a_Numero([3, 4, 1, 5])) 