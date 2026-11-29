with open('notas.txt', 'r', encoding='utf-8') as notas:
    notas.readline()
    aprovados_lista = []
    soma = 0 
    total_alunos = 0
    for linha in notas:
        aluno = linha.strip().split(';')

        if float(aluno[1]) >= 7:
            aprovados_lista.append(f'{aluno[0]} - Media: {aluno[1]}\n')

        soma += float(aluno[1])
        total_alunos += 1

    media = soma / total_alunos
    print(media)
        
with open('aprovados.txt', 'w', encoding='utf-8') as aprovados:
    aprovados.write("Aprovados:\n")

    aprovados.writelines(aprovados_lista)

print("Qauntidade de alunos aprovados: ", len(aprovados_lista))