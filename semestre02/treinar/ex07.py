from pathlib import Path
import os
import csv, json

with open('produtos.csv', 'w', encoding='utf-8') as arquivo_produtos:

    arquivo_produtos.write("item;categoria;preco\nCaderno;Papelaria;18.50\nCaneta;Papelaria;3.00\nMochila;Acessorios;120.00\n")


with open('produtos.csv', 'r', encoding='utf-8') as arquivo_produtos:
    produtos = csv.DictReader(arquivo_produtos, delimiter=';')

    soma = 0

    for linha in produtos:
        
        if linha['categoria'] == 'Papelaria':
            soma += float(linha['preco'])
            
        # print(linha)
    resultado = {
        "categoria": "Papelaria",
        "Soma": soma
    }

    # print(resultado)
pasta = Path('saida') 
pasta.mkdir(parents=True, exist_ok=True)

with open('saida/resumo.json', 'w', encoding='utf-8') as somatorio:
    json.dump(resultado, somatorio, indent=4, ensure_ascii=False)
