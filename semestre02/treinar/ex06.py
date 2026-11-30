import sys

menu = 1
while menu != 0:

    try:
        with open('clientes.txt', 'r', encoding='utf-8') as arquivo_clientes:
            dados_clientes = arquivo_clientes.readlines()
    except FileNotFoundError:
        print("Arquivo não encontrado")
    except PermissionError:
        print("Permissao negada")
    except OSError:
        print("Erro os")
    

    menu = int(input("\n0- Sair\n1- Cadastrar dados \n2- Listar todos os clientes \n3- Consultar um cliente \n4- Atualizar um cadastro \n5- Deletar um cliente \nEscolha uma opção: "))

    if menu == 1:

        cpf = input("Digite o cpf: ")
        valido = True

        for linha in dados_clientes:
            if linha.strip():
                cliente = linha.strip().split(';')
                if cliente[0] == cpf:
                    valido = False
                    print("CPF ja cadastrado!")
                    break

        if not valido:
            continue

        nome = input("Digite o nome: ")
        telefone = input("Digite o telefone: ")
        plano = input("Digite o plano de saude: ")

        with open('clientes.txt', 'a', encoding='utf-8') as arquivo_clientes:
            arquivo_clientes.write(f"{cpf};{nome};{telefone};{plano}\n")
            print("Dados cadastrados!")

    if menu == 2:
        print("Relatorio de clientes:")
        for linha in dados_clientes:
            if linha.strip():
                cliente = linha.strip().split(';')
                print(f"\nCPF: {cliente[0]}")
                print(f"Nome: {cliente[1]}")
                print(f"Telefone: {cliente[2]}")
                print(f"Plano de Saude: {cliente[3]}")

    if menu == 3:
        cpf = input("\nDigite o cpf do cliente que deseja consultar: ")
        encontrou = False

        for linha in dados_clientes:
            if linha.strip():
                cliente = linha.strip().split(';')
                if cliente[0] == cpf:
                    encontrou = True
                    print(f"\nCPF: {cliente[0]}")
                    print(f"Nome: {cliente[1]}")
                    print(f"Telefone: {cliente[2]}")
                    print(f"Plano de Saude: {cliente[3]}")
        
        if not encontrou:
            print("Cliente nao encontrado!")

    if menu == 4:
        cpf = input("\nDigite o cpf do cliente que deseja atualizar: ")
        encontrou = False
        nova_lista = []

        for linha in dados_clientes:
            if linha.strip():
                cliente = linha.strip().split(';')
                if cliente[0] == cpf:
                    telefone = input("Digite o novo telefone: ")
                    plano = input("Digite o novo plano de saude: ")
                    encontrou = True
                    nova_lista.append(f"{cliente[0]};{cliente[1]};{telefone};{plano}\n")
                else:
                    nova_lista.append(f"{cliente[0]};{cliente[1]};{cliente[2]};{cliente[3]}\n")
                
        
        if encontrou:
            with open('clientes.txt', 'w', encoding='utf-8') as arquivo_clientes:
                arquivo_clientes.writelines(nova_lista)

        else:
            print("Cliente não encontrado!")

    if menu == 5:
        cpf = input("\nDigite o cpf do cliente que deseja deletar: ")
        encontrou = False
        nova_lista = []

        for linha in dados_clientes:
            if linha.strip():
                cliente = linha.strip().split(';')
                if cliente[0] == cpf:
                    encontrou = True
                else:
                    nova_lista.append(f"{cliente[0]};{cliente[1]};{cliente[2]};{cliente[3]}\n")
        
        if encontrou:
            with open('clientes.txt', 'w', encoding='utf-8') as arquivo_cliente:
                arquivo_cliente.writelines(nova_lista)
        else:
            print("Cliente não encontrado!")
