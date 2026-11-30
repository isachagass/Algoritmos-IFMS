def repeticao(texto, letra):

    if len(texto) == 0:
        return 0
    if texto[0] == letra:
        valor = 1
    else:
        valor = 0
    
    return valor + repeticao(texto[1:], letra)
    
print("repeticao: ",repeticao("banana", "a"))
    
