def encontrar(lista, num):

    if len(lista) == 0:
        return False

    if lista[0] == num:
        return True

    return encontrar(lista[1:], num)

print("Existe: ",encontrar([1,2,3,4,5], 7))
    