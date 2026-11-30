def somar_aninhado(lista):

    if len(lista) == 0:
        return 0

    if isinstance(lista[0], list):
        valor = somar_aninhado(lista[0])
    else:
        valor = lista[0]

    return valor + somar_aninhado(lista[1:])

print("Soma", somar_aninhado([100, [50, 25], [10, [5, 10]]]))