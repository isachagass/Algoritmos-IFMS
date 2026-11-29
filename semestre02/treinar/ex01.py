arquivo = open(
    file='dados.txt',
    mode='w',
    buffering=-1,
    encoding='utf-8',
    errors='replace'
)
arquivo.write('Nome;Preco\n')
arquivo.close()

arquivo = open(
    file='dados.txt',
    mode='a',
    buffering=-1,
    encoding='utf-8',
    errors='replace'
)

for i in range(1,4):
    nome = input(f"Digite o nome do {i}º produto: ")
    preco = input(f"Digite o preço do {i}º produto: ")
    print("\n")

    arquivo.write(f'{nome};{preco}\n')


arquivo.close()

arquivo = open(
    file='dados.txt',
    mode='r',
    buffering=-1,
    encoding='utf-8',
    errors='replace'
)

arquivo.readline()

soma = 0

for linha in arquivo:
    produto = linha.strip().split(';')
    soma += float(produto[1])

arquivo.close()

print("Soma total: R$",soma)