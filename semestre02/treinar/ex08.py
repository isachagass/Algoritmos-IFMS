with open('turma.txt', 'r', encoding='utf-8') as turma:
    alunos = turma.readlines()

final = []
nova_turma = []

for linha in alunos:
    if linha.strip():
        aluno = linha.strip().split(';')
        if float(aluno[2]) >= 7 and int(aluno[3]) <= 10:
            final.append(f"{aluno[1]} - Aprovado (Media: {aluno[2]})\n")
        
        if int(aluno[3]) <= 10:
            nova_turma.append(linha)

        

with open('turma.txt', 'w', encoding='utf-8') as turma:
    turma.writelines(nova_turma)



with open('situacao_final.txt', 'w', encoding='utf-8') as situacao_final:
    situacao_final.writelines(final)

        