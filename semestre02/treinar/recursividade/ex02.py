def somar_lista(lista):

    if len(lista) == 0:
        return 0
    
    return lista[0] + somar_lista(lista[1:])

print(somar_lista([10,20,30,40,50]))
