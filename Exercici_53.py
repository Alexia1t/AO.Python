def index_paraula(llista, paraula):
    inici = 0
    final = len(llista) - 1
    while inici <= final:
        mig = (inici + final) // 2
        if llista[mig] == paraula:
            return mig
        elif llista[mig] < paraula:
            inici = mig + 1
        else:
            final = mig - 1
    return -1

# Proves
paraules = ["blau", "groc", "negre", "rosa", "verd"]
print(index_paraula(paraules, "negre"))   
print(index_paraula(paraules, "taronja")) 