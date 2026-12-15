primers = []

for n in range(2, 101):
    es_primer = True
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            es_primer = False
            break
    if es_primer:
        primers.append(n)

print("Números primers entre 1 i 100:")
print(*primers)
print(f"En total n'hi ha {len(primers)}") 