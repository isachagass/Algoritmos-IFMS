from pathlib import Path
import os
import sys

pasta = Path('dados')
caminho_estoque = pasta / 'estoque.txt'

try:
    arquivo = open(caminho_estoque, 'r', encoding='utf-8')

except FileNotFoundError:
    print(f'ERRO: O arquivo {caminho_estoque} não foi encontrado!')

else:
    total = 0
    estoque_critico = []

    for i in arquivo:
        dados = i.strip().split(';')
        total += float(dados[1])*float(dados[2])

        if float(dados[1]) < 5:
            estoque_critico.append(f'{dados[0]};{10*float(dados[2])}\n')

    print("Total de estoque parado: R$", total)

finally:
    print('Encerrando estoque.txt')
    arquivo.close()
    


caminho_reposicao = pasta / 'alerta_reposicao.txt'

try:
    arquivo = open(caminho_reposicao, 'w', encoding='utf-8')

    if estoque_critico and len(estoque_critico) > 0:
        arquivo.writelines(estoque_critico)
finally:
    print("Encerrando alerta")
    arquivo.close()