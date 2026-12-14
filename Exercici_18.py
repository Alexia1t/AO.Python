def es_vocal(c):
    """Retorna True si el caràcter és una vocal, False en cas contrari."""
    vocals = "aeiouàáèéíïòóúüAEIOUÀÁÈÉÍÏÒÓÚÜ"
    return c in vocals


print(es_vocal("a"))    
print(es_vocal("E"))    
print(es_vocal("ò"))    
print(es_vocal("b"))    
print(es_vocal("7"))    
print(es_vocal("Z"))
