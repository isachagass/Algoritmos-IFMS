import json, csv

with open('vendas.csv', 'r', encoding='utf-8') as arq_vendas:
    dados = csv.DictReader(arq_vendas, delimiter=';')
    total = 0
    vendedores = {}
    maior = 0
    maior_vend = 0

    for i in dados:
        vendedor = i['vendedor']
        valor = float(i['valor'])
        total += valor

        if vendedor not in vendedores:
            vendedores[i['vendedor']] = valor
        else:
            total_vendas = vendedores[vendedor]
            vendedores[vendedor] = total_vendas+valor

    for nome, valor in vendedores.items():
        if valor > maior:
            maior = valor
            maior_vend = nome

        
        
    print(f'Total de vendas geral: {total}')
    print(f'Total de vendas por vendedor: {vendedores}')
    print(f'Campeao de vendas: {maior_vend} com {maior} vendas')

resumo_final = {
    'faturamento_total': total,
    'total_vendedor': vendedores,
    'campea_vendas' : maior_vend
}

with open('resumo_vendas.json', 'w', encoding='utf-8') as  resumo:
    json.dump(resumo_final, resumo, indent=4, ensure_ascii=False)