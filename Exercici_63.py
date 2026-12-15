def comencen_per(paraules, lletra):
    return list(filter(lambda p: p.startswith(lletra), paraules))

print(comencen_per(["maria", "manta", "peu", "mà"], "p")) 