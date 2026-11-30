def contagem_regressiva(n):
    if n == 0:
        return print("Fim")

    print(n)

    return contagem_regressiva(n-1)

contagem_regressiva(3)