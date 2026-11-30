alunos = []
opcao = 0
while opcao != 5:
    print('''
          \n======Cadastro e alunos======
          1 - Cadastrar aluno
          2 - Listar alunos
          3 - Remover aluno
          4 - Quantidade de alunos
          5 - Sair
          ''')
    opcao = int(input("\nEscolha unma opcao: "))
    if opcao == 1:
        nome = input("Digite o nome do aluno: ")
        alunos.append(nome)
        print("Aluno cadastrado com sucesso!")
    elif opcao == 2:
        if len(alunos) > 0: