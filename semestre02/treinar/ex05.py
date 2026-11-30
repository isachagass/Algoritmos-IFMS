
with open('acervo.txt', 'r', encoding='utf-8') as arquivo:
    linhas = arquivo.readlines()

print("Exemplares disponiveis:")
for linha in linhas:
    dados = linha.strip().split(';')
    if int(dados[2]) > 0:
        print(f"\nLivro:{dados[1]}")
        print(f"Quantidade:{dados[2]}")

codigo = input("Digite o codigo do livro para pegar emprestado: ")

nova_lista = []
encontrado = False
emprestimo = []

for linha in linhas:
    dados = linha.strip().split(';')
    quantidade = int(dados[2])
    if dados[0] == codigo:
        encontrado = True
        if(quantidade == 0):
            print("Livro indisponivel!")
        else:
            quantidade -= 1
            print("emprestado")
            emprestimo.append(f"Livro emprestado: {dados[1]} (Codigo: {dados[0]})\n")

    
    nova_lista.append(f'{dados[0]};{dados[1]};{quantidade}\n')

with open( 'acervo.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.writelines(nova_lista)

with open( 'emprestimos.txt', 'a', encoding='utf-8') as arquivo:
    arquivo.writelines(emprestimo)

if not encontrado:
    print("Codigo não encontrado")